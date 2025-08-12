import os
import sys
import shutil
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image
import pillow_heif
from pathlib import Path
try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
    DND_AVAILABLE = True
except ImportError:
    DND_AVAILABLE = False

class ImageConverterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Converter - Convert to JPG")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Set window icon (works for both script and executable)
        try:
            # Try different icon paths for bundled vs script execution
            if getattr(sys, 'frozen', False):
                # Running as PyInstaller executable
                icon_path = os.path.join(sys._MEIPASS, "icon.ico")
            else:
                # Running as script
                icon_path = os.path.join(os.path.dirname(__file__), "icon.ico")
            
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception:
            # Fallback: no icon if there's any issue
            pass
        
        # Enable HEIC/HEIF support
        pillow_heif.register_heif_opener()
        
        # Variables
        self.input_folder = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.is_converting = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Image Converter", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input folder selection
        ttk.Label(main_frame, text="Input Folder:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.input_entry = ttk.Entry(main_frame, textvariable=self.input_folder, width=50)
        self.input_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=5)
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_input_folder).grid(row=1, column=2, pady=5)
        
        # Output folder selection
        ttk.Label(main_frame, text="Output Folder:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.output_entry = ttk.Entry(main_frame, textvariable=self.output_folder, width=50)
        self.output_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=5)
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_output_folder).grid(row=2, column=2, pady=5)
        
        # Instructions area
        info_frame = ttk.LabelFrame(main_frame, text="Instructions", padding="15")
        info_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=20)
        
        info_label = ttk.Label(info_frame, 
                              text="• Drag folders directly to the Input/Output fields above\n"
                                   "• Or use the Browse buttons to select folders\n"
                                   "• Supported formats: PNG, HEIC, TIFF, BMP, WebP → JPG",
                              justify=tk.LEFT, font=("Arial", 9))
        info_label.pack(anchor=tk.W)
        
        # Progress section
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding="10")
        progress_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        progress_frame.columnconfigure(0, weight=1)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                          maximum=100, length=400)
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)
        
        self.status_label = ttk.Label(progress_frame, text="Ready to convert images")
        self.status_label.grid(row=1, column=0, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=20)
        
        self.convert_button = ttk.Button(button_frame, text="Start Conversion", 
                                       command=self.start_conversion, style="Accent.TButton")
        self.convert_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = ttk.Button(button_frame, text="Stop", 
                                    command=self.stop_conversion, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_fields).pack(side=tk.LEFT, padx=5)
        
        # Log area
        log_frame = ttk.LabelFrame(main_frame, text="Conversion Log", padding="5")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
        
        self.log_text = tk.Text(log_frame, height=8, wrap=tk.WORD)
        log_scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Setup drag and drop
        self.setup_drag_drop()
        
    def setup_drag_drop(self):
        if DND_AVAILABLE:
            # Enable drag and drop for input and output entry fields
            self.input_entry.drop_target_register(DND_FILES)
            self.input_entry.dnd_bind('<<Drop>>', self.on_input_drop)
            
            self.output_entry.drop_target_register(DND_FILES)
            self.output_entry.dnd_bind('<<Drop>>', self.on_output_drop)
            
    def on_input_drop(self, event):
        # Handle dropped files/folders for input field
        files = self.root.tk.splitlist(event.data)
        if files:
            first_path = files[0]
            if os.path.isdir(first_path):
                self.input_folder.set(first_path)
                self.log_message(f"Input folder set: {first_path}")
            else:
                # If it's a file, use its parent directory
                parent_dir = os.path.dirname(first_path)
                self.input_folder.set(parent_dir)
                self.log_message(f"Input folder set to: {parent_dir}")
                
    def on_output_drop(self, event):
        # Handle dropped folders for output field
        files = self.root.tk.splitlist(event.data)
        if files:
            first_path = files[0]
            if os.path.isdir(first_path):
                self.output_folder.set(first_path)
                self.log_message(f"Output folder set: {first_path}")
            else:
                # If it's a file, use its parent directory
                parent_dir = os.path.dirname(first_path)
                self.output_folder.set(parent_dir)
                self.log_message(f"Output folder set to: {parent_dir}")
            
    def browse_input_folder(self):
        folder = filedialog.askdirectory(title="Select Input Folder")
        if folder:
            self.input_folder.set(folder)
            
    def browse_output_folder(self):
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_folder.set(folder)
            
    def clear_fields(self):
        self.input_folder.set("")
        self.output_folder.set("")
        self.log_text.delete(1.0, tk.END)
        self.progress_var.set(0)
        self.status_label.config(text="Ready to convert images")
        
    def log_message(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def start_conversion(self):
        if not self.input_folder.get() or not self.output_folder.get():
            messagebox.showerror("Error", "Please select both input and output folders")
            return
            
        if not os.path.exists(self.input_folder.get()):
            messagebox.showerror("Error", "Input folder does not exist")
            return
            
        self.is_converting = True
        self.convert_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        
        # Start conversion in separate thread
        thread = threading.Thread(target=self.convert_images)
        thread.daemon = True
        thread.start()
        
    def stop_conversion(self):
        self.is_converting = False
        self.convert_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.log_message("Conversion stopped by user")
        
    def convert_images(self):
        try:
            input_dir = self.input_folder.get()
            output_dir = self.output_folder.get()
            
            # Create output folder if it doesn't exist
            os.makedirs(output_dir, exist_ok=True)
            
            # Get list of files to process
            files_to_process = [f for f in os.listdir(input_dir) 
                              if os.path.isfile(os.path.join(input_dir, f))]
            
            if not files_to_process:
                self.log_message("No files found in input folder")
                self.conversion_finished()
                return
                
            total_files = len(files_to_process)
            self.log_message(f"Found {total_files} files to process")
            
            converted_count = 0
            skipped_count = 0
            error_count = 0
            
            for i, filename in enumerate(files_to_process):
                if not self.is_converting:
                    break
                    
                file_path = os.path.join(input_dir, filename)
                new_filename = os.path.splitext(filename)[0] + ".jpg"
                output_path = os.path.join(output_dir, new_filename)
                
                # Update progress
                progress = (i / total_files) * 100
                self.progress_var.set(progress)
                self.status_label.config(text=f"Processing: {filename}")
                
                # Skip if already converted
                if os.path.exists(output_path):
                    self.log_message(f"Skipping (already exists): {new_filename}")
                    skipped_count += 1
                    continue
                    
                try:
                    # If it's already a JPG file, just copy it
                    if filename.lower().endswith(('.jpg', '.jpeg')):
                        shutil.copy2(file_path, output_path)
                        self.log_message(f"Copied: {filename} -> {new_filename}")
                        converted_count += 1
                    else:
                        # Convert other formats to JPG
                        with Image.open(file_path) as img:
                            # Handle transparency by adding white background
                            if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                                # Create white background
                                background = Image.new('RGB', img.size, (255, 255, 255))
                                if img.mode == 'P':
                                    img = img.convert('RGBA')
                                background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                                rgb_img = background
                            else:
                                rgb_img = img.convert("RGB")
                            rgb_img.save(output_path, "JPEG", quality=95)
                        self.log_message(f"Converted: {filename} -> {new_filename}")
                        converted_count += 1
                        
                except Exception as e:
                    self.log_message(f"Error processing {filename}: {e}")
                    error_count += 1
                    
            # Final progress update
            self.progress_var.set(100)
            self.status_label.config(text="Conversion completed!")
            
            # Summary
            self.log_message(f"\n=== CONVERSION SUMMARY ===")
            self.log_message(f"Total files: {total_files}")
            self.log_message(f"Converted: {converted_count}")
            self.log_message(f"Skipped: {skipped_count}")
            self.log_message(f"Errors: {error_count}")
            
            if error_count == 0:
                messagebox.showinfo("Success", f"Conversion completed!\n"
                                              f"Converted: {converted_count} files\n"
                                              f"Skipped: {skipped_count} files")
            else:
                messagebox.showwarning("Completed with errors", 
                                     f"Conversion completed with {error_count} errors.\n"
                                     f"Check the log for details.")
                
        except Exception as e:
            self.log_message(f"Fatal error: {e}")
            messagebox.showerror("Error", f"An error occurred: {e}")
            
        finally:
            self.conversion_finished()
            
    def conversion_finished(self):
        self.is_converting = False
        self.convert_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)

def main():
    # Initialize with drag-and-drop support if available
    if DND_AVAILABLE:
        root = TkinterDnD.Tk()
    else:
        root = tk.Tk()
    
    # Set up modern theme
    style = ttk.Style()
    style.theme_use('vista' if 'vista' in style.theme_names() else 'default')
    
    app = ImageConverterGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
