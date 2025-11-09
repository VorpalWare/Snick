# snick.py
# The Snick Text Editor for VorpaLine OS.

import uos
import sys
import utils # <-- CRITICAL: Imports shared utilities

# --- Core File I/O Functions ---

def create_or_append_file(filename, mode='a', base_path=''):
    """
    Prompts the user for text and writes it to a file.
    Mode 'w' = overwrite/new file. Mode 'a' = append (default).
    """
    if not filename.endswith('.txt') and '.' not in filename:
        filename += '.txt'
    
    # Construct the full path
    full_path = base_path + '/' + filename if base_path else filename
    full_path = full_path.lstrip('/')

    # Check for file existence to inform the user
    try:
        # Check if file exists in the target directory
        file_exists = False
        ls_path = base_path if base_path else ''
        if filename in uos.listdir(ls_path):
             file_exists = True
    except OSError:
        file_exists = False # Directory might not exist yet

    if mode == 'w' and file_exists:
        print(f"\n⚠️ WARNING: '/{full_path}' will be OVERWRITTEN.")
    elif mode == 'a':
        print(f"\nEditing/Appending to '/{full_path}'.")
    
    print("Enter text below (End with an empty line and Ctrl+D):")
    
    try:
        with open(full_path, mode) as f:
            while True:
                line = input()
                if line == '': # Empty line sentinel
                    break
                f.write(line + '\n')
        
        print(f"\n✅ File '/{full_path}' saved successfully.")
        
    except OSError as e:
        print(f"\n❌ Error saving file '/{full_path}': {e}")
        print("NOTE: Internal flash or SD card may be full/not mounted.")

# --- Interactive Mode Loop ---

def interactive_loop(current_dir):
    """The interactive shell for Snick."""
    while True:
        # --- REFACTOR: Use utils for file listing ---
        files, path = utils.list_files(current_dir)
        utils.print_files(files, path)
        
        print("\n--- Snick Text Editor ---")
        command = input("Cmd (n=New, a=Append, v=View, q=Quit): ").strip().lower()

        if command == 'q':
            break
        
        elif command == 'n':
            filename = input("New Filename: ").strip()
            if filename:
                create_or_append_file(filename, mode='w', base_path=current_dir)
            
        elif command == 'a':
            filename = input("Append to Filename: ").strip()
            if filename:
                create_or_append_file(filename, mode='a', base_path=current_dir)
                
        elif command == 'v':
            filename = input("View Filename: ").strip()
            if filename:
                # --- REFACTOR: Use utils.cat_file for viewing ---
                utils.cat_file(filename, base_path=current_dir)
                
        else:
            print("Invalid command. Please use n, a, v, or q.")


# --- Main Entry Point (Called by shell.py) ---

def run_snick(parts, current_dir=''):
    """
    Main entry point for Snick. Handles command line options or interactive mode.
    parts: List of command arguments (e.g., ['snick', '-c', 'test.md'])
    current_dir: The shell's current working directory (e.g., 'sd')
    """
    
    # --- Check for immediate file creation/editing options ---
    
    # Check for '-c' or '--create' option
    if len(parts) >= 2 and parts[1].lower() in ('-c', '--create'):
        if len(parts) == 3:
            filename = parts[2]
            print(f"\n<<< Creating/Overwriting file: {filename} >>>")
            create_or_append_file(filename, mode='w', base_path=current_dir)
            return # Exit back to shell
        else:
            print("❌ Snick Error: Must provide a filename after -c or --create.")
            return # Exit back to shell
    
    # --- Fallback to Interactive Mode ---
    
    print("\n<<< Launching Snick Interactive Editor >>>")
    interactive_loop(current_dir)


if __name__ == '__main__':
    # Standalone execution test (assumes running on device with no args)
    run_snick(['snick'])