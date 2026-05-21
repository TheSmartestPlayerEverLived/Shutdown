import os
import platform

def shutdown_computer():
    """
    Detects the OS and initiates a system shutdown.
    """
    system_name = platform.system()
    
    if system_name == "Windows":
        # Windows: /s for shutdown, /t 1 for 1-second delay
        os.system("shutdown /s /t 1")
    elif system_name == "Linux" or system_name == "Darwin": # Darwin is macOS
        # Linux/macOS: shutdown -h now initiates an immediate halt
        os.system("sudo shutdown -h now")
    else:
        print(f"Error: {system_name} is an unsupported operating system.")

# Example usage:
# shutdown_computer()
