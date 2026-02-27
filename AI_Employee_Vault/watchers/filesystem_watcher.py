"""
filesystem_watcher.py - Monitors a drop folder for new files

This is the Bronze Tier watcher implementation. It monitors a designated
folder for new files and creates action files in the Needs_Action folder
for Claude Code to process.

Usage:
    python filesystem_watcher.py --vault-path "C:/Users/username/AI_Employee_Vault"
    
Or with default path:
    python filesystem_watcher.py
"""

import argparse
import hashlib
import shutil
import time
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional

from base_watcher import BaseWatcher
from watchdog.observers import Observer
from watchdog.events import FileSystemEvent, FileSystemEventHandler


class FileDropHandler(FileSystemEventHandler):
    """Handles file system events for the drop folder."""
    
    def __init__(self, watcher: 'FileSystemWatcher'):
        self.watcher = watcher
        self.logger = watcher.logger
    
    def on_created(self, event: FileSystemEvent) -> None:
        """Called when a file or directory is created."""
        if event.is_directory:
            return
        
        source_path = Path(event.src_path)
        self.logger.info(f'New file detected: {source_path.name}')
        
        # Create action file for the new file
        self.watcher.process_new_file(source_path)


class FileSystemWatcher(BaseWatcher):
    """
    Watches a drop folder for new files and creates action files.
    
    When a new file is dropped into the monitored folder, this watcher:
    1. Copies the file to the vault's file storage area
    2. Creates a .md action file in Needs_Action with metadata
    3. Claude Code can then process the file based on its type
    """
    
    def __init__(self, vault_path: str, drop_folder: Optional[str] = None, check_interval: int = 5):
        """
        Initialize the filesystem watcher.
        
        Args:
            vault_path: Path to the Obsidian vault root
            drop_folder: Path to the folder to monitor (default: vault/Inbox)
            check_interval: Seconds between checks (default: 5 for responsive file drops)
        """
        super().__init__(vault_path, check_interval)
        
        # Setup drop folder
        if drop_folder:
            self.drop_folder = Path(drop_folder)
        else:
            self.drop_folder = self.inbox / 'Drop'
        
        # Create file storage folder
        self.file_storage = self.vault_path / 'Files'
        
        # Ensure directories exist
        self.drop_folder.mkdir(parents=True, exist_ok=True)
        self.file_storage.mkdir(parents=True, exist_ok=True)
        
        # Track processed files by hash to avoid duplicates
        self.processed_hashes: set = set()
        
        # Load existing file hashes
        self._load_processed_hashes()
    
    def _load_processed_hashes(self) -> None:
        """Load hashes of already-processed files to avoid re-processing."""
        hash_file = self.vault_path / '.processed_files'
        if hash_file.exists():
            try:
                self.processed_hashes = set(hash_file.read_text().splitlines())
                self.logger.info(f'Loaded {len(self.processed_hashes)} processed file hashes')
            except Exception as e:
                self.logger.warning(f'Could not load processed hashes: {e}')
    
    def _save_hash(self, file_hash: str) -> None:
        """Save a file hash to the processed list."""
        self.processed_hashes.add(file_hash)
        hash_file = self.vault_path / '.processed_files'
        try:
            hash_file.write_text('\n'.join(self.processed_hashes))
        except Exception as e:
            self.logger.warning(f'Could not save hash: {e}')
    
    def _calculate_hash(self, file_path: Path) -> str:
        """Calculate SHA256 hash of a file."""
        sha256_hash = hashlib.sha256()
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    
    def _get_file_type_category(self, file_path: Path) -> str:
        """Determine the category of a file based on extension."""
        extension = file_path.suffix.lower()
        
        categories = {
            'document': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'],
            'spreadsheet': ['.xls', '.xlsx', '.csv', '.ods'],
            'presentation': ['.ppt', '.pptx', '.odp'],
            'image': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
            'archive': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'code': ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.go', '.rs', '.rb'],
            'data': ['.json', '.xml', '.yaml', '.yml', '.sql'],
        }
        
        for category, extensions in categories.items():
            if extension in extensions:
                return category
        
        return 'other'
    
    def process_new_file(self, source_path: Path) -> Optional[Path]:
        """
        Process a newly dropped file.
        
        Args:
            source_path: Path to the new file
            
        Returns:
            Path to the created action file, or None if skipped
        """
        try:
            # Calculate hash to check for duplicates
            file_hash = self._calculate_hash(source_path)
            
            if file_hash in self.processed_hashes:
                self.logger.info(f'File already processed: {source_path.name}')
                return None
            
            # Get file info
            file_size = source_path.stat().st_size
            file_category = self._get_file_type_category(source_path)
            
            # Copy file to vault storage
            dest_path = self.file_storage / f'{datetime.now().strftime("%Y%m%d")}_{source_path.name}'
            shutil.copy2(source_path, dest_path)
            self.logger.info(f'Copied file to vault: {dest_path.name}')
            
            # Create action file
            action_file = self.create_action_file({
                'source_path': source_path,
                'dest_path': dest_path,
                'hash': file_hash,
                'size': file_size,
                'category': file_category
            })
            
            # Save hash
            self._save_hash(file_hash)
            
            # Optionally remove from drop folder after processing
            # source_path.unlink()  # Uncomment to auto-clean drop folder
            
            return action_file
            
        except Exception as e:
            self.logger.error(f'Error processing file {source_path}: {e}', exc_info=True)
            return None
    
    def check_for_updates(self) -> List[Dict[str, Any]]:
        """
        Check the drop folder for new files.
        
        Note: This method is called by the base class but for the
        event-driven filesystem watcher, most processing happens
        in the FileDropHandler. This checks for any files that
        might have been added before the watcher started.
        
        Returns:
            List of new files to process
        """
        new_files = []
        
        for file_path in self.drop_folder.iterdir():
            if file_path.is_file():
                file_hash = self._calculate_hash(file_path)
                if file_hash not in self.processed_hashes:
                    new_files.append({
                        'source_path': file_path,
                        'hash': file_hash
                    })
        
        return new_files
    
    def create_action_file(self, item: Dict[str, Any]) -> Optional[Path]:
        """
        Create a .md action file for a new file drop.
        
        Args:
            item: Dictionary containing file information
            
        Returns:
            Path to the created action file
        """
        source_path = item['source_path']
        dest_path = item.get('dest_path', source_path)
        file_hash = item['hash']
        file_size = item.get('size', source_path.stat().st_size)
        file_category = item.get('category', self._get_file_type_category(source_path))
        
        # Generate filename
        filename = self._generate_filename('FILE', source_path.stem)
        filepath = self.needs_action / filename
        
        # Create human-readable size
        size_kb = file_size / 1024
        if size_kb < 1024:
            size_str = f"{size_kb:.1f} KB"
        else:
            size_str = f"{size_kb / 1024:.1f} MB"
        
        # Create action file content
        content = self._create_frontmatter(
            item_type='file_drop',
            original_name=f'"{source_path.name}"',
            stored_path=f'"{dest_path}"',
            file_hash=f'"{file_hash}"',
            size=f'"{size_str}"',
            category=f'"{file_category}"',
            priority='normal'
        )
        
        content += f"""# 📄 File Dropped for Processing

**Original Name:** {source_path.name}
**Stored At:** `{dest_path}`
**Size:** {size_str}
**Category:** {file_category}
**Detected:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

---

## 📋 File Details

| Property | Value |
|----------|-------|
| Extension | {source_path.suffix} |
| Category | {file_category} |
| Hash | `{file_hash[:16]}...` |

---

## ✅ Suggested Actions

- [ ] Review file contents
- [ ] Categorize and tag appropriately
- [ ] Take required action based on file type
- [ ] Move to Done when complete

---

## 📝 Notes

*Add notes about processing this file here*

"""

        filepath.write_text(content, encoding='utf-8')
        self.logger.info(f'Created action file: {filepath.name}')

        return filepath
    
    def run(self) -> None:
        """
        Run the filesystem watcher with event-driven monitoring.
        
        Uses watchdog for real-time file system event monitoring
        instead of polling.
        """
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Vault path: {self.vault_path}')
        self.logger.info(f'Drop folder: {self.drop_folder}')
        
        # Setup event handler and observer
        event_handler = FileDropHandler(self)
        observer = Observer()
        observer.schedule(event_handler, str(self.drop_folder), recursive=False)
        observer.start()
        
        self.logger.info(f'Watching for new files in: {self.drop_folder}')
        self.logger.info('Press Ctrl+C to stop')
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.logger.info(f'{self.__class__.__name__} stopped by user')
            observer.stop()
        except Exception as e:
            self.logger.error(f'Fatal error: {e}', exc_info=True)
            observer.stop()
        
        observer.join()


def main():
    """Main entry point for the filesystem watcher."""
    parser = argparse.ArgumentParser(
        description='Monitor a folder for new files and create action items'
    )
    # Default to the hackathon vault path
    default_vault = Path(r'H:\Hackthon-0\AI_Employee_Vault')
    parser.add_argument(
        '--vault-path',
        type=str,
        default=str(default_vault),
        help=f'Path to the Obsidian vault (default: {default_vault})'
    )
    parser.add_argument(
        '--drop-folder',
        type=str,
        default=None,
        help='Path to the drop folder (default: vault/Inbox/Drop)'
    )
    
    args = parser.parse_args()
    
    watcher = FileSystemWatcher(
        vault_path=args.vault_path,
        drop_folder=args.drop_folder
    )
    watcher.run()


if __name__ == '__main__':
    main()
