"""
GUI implementation for the Caesar Cipher Tool.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pyperclip
from cipher import CaesarCipher

class CaesarCipherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Caesar Cipher Tool")
        self.root.geometry("800x700")
        self.root.minsize(700, 600)
        
        # Initialize cipher engine
        self.cipher = CaesarCipher()
        
        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Colors
        self.bg_color = "#f0f8ff"
        self.button_color = "#4CAF50"
        self.text_bg = "#ffffff"
        self.accent_color = "#2196F3"
        
        self.root.configure(bg=self.bg_color)
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.encrypt_tab = ttk.Frame(self.notebook)
        self.decrypt_tab = ttk.Frame(self.notebook)
        self.brute_force_tab = ttk.Frame(self.notebook)
        self.settings_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.encrypt_tab, text='Encrypt')
        self.notebook.add(self.decrypt_tab, text='Decrypt')
        self.notebook.add(self.brute_force_tab, text='Brute Force')
        self.notebook.add(self.settings_tab, text='Settings')
        
        # Setup each tab
        self.setup_encrypt_tab()
        self.setup_decrypt_tab()
        self.setup_brute_force_tab()
        self.setup_settings_tab()
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def setup_encrypt_tab(self):
        # Input frame
        input_frame = ttk.LabelFrame(self.encrypt_tab, text="Input Text", padding=10)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        self.encrypt_input = scrolledtext.ScrolledText(input_frame, height=8, wrap=tk.WORD)
        self.encrypt_input.pack(fill='both', expand=True)
        
        # Options frame
        options_frame = ttk.Frame(self.encrypt_tab)
        options_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(options_frame, text="Shift Value:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.encrypt_shift = ttk.Spinbox(options_frame, from_=1, to=25, width=5)
        self.encrypt_shift.set(3)
        self.encrypt_shift.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        # Buttons frame
        button_frame = ttk.Frame(self.encrypt_tab)
        button_frame.pack(fill='x', padx=10, pady=5)
        
        encrypt_btn = ttk.Button(button_frame, text="Encrypt", command=self.perform_encryption)
        encrypt_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(button_frame, text="Clear", command=lambda: self.encrypt_input.delete(1.0, tk.END))
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Output frame
        output_frame = ttk.LabelFrame(self.encrypt_tab, text="Encrypted Text", padding=10)
        output_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.encrypt_output = scrolledtext.ScrolledText(output_frame, height=8, wrap=tk.WORD, state=tk.DISABLED)
        self.encrypt_output.pack(fill='both', expand=True)
        
        # Copy button
        copy_btn = ttk.Button(output_frame, text="Copy to Clipboard", command=self.copy_encrypted)
        copy_btn.pack(side=tk.BOTTOM, pady=5)
    
    def setup_decrypt_tab(self):
        # Similar to encrypt tab but for decryption
        input_frame = ttk.LabelFrame(self.decrypt_tab, text="Encrypted Text", padding=10)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        self.decrypt_input = scrolledtext.ScrolledText(input_frame, height=8, wrap=tk.WORD)
        self.decrypt_input.pack(fill='both', expand=True)
        
        options_frame = ttk.Frame(self.decrypt_tab)
        options_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(options_frame, text="Shift Value:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.decrypt_shift = ttk.Spinbox(options_frame, from_=1, to=25, width=5)
        self.decrypt_shift.set(3)
        self.decrypt_shift.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        button_frame = ttk.Frame(self.decrypt_tab)
        button_frame.pack(fill='x', padx=10, pady=5)
        
        decrypt_btn = ttk.Button(button_frame, text="Decrypt", command=self.perform_decryption)
        decrypt_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(button_frame, text="Clear", command=lambda: self.decrypt_input.delete(1.0, tk.END))
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        output_frame = ttk.LabelFrame(self.decrypt_tab, text="Decrypted Text", padding=10)
        output_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.decrypt_output = scrolledtext.ScrolledText(output_frame, height=8, wrap=tk.WORD, state=tk.DISABLED)
        self.decrypt_output.pack(fill='both', expand=True)
        
        copy_btn = ttk.Button(output_frame, text="Copy to Clipboard", command=self.copy_decrypted)
        copy_btn.pack(side=tk.BOTTOM, pady=5)
    
    def setup_brute_force_tab(self):
        input_frame = ttk.LabelFrame(self.brute_force_tab, text="Encrypted Text", padding=10)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        self.brute_force_input = scrolledtext.ScrolledText(input_frame, height=6, wrap=tk.WORD)
        self.brute_force_input.pack(fill='both', expand=True)
        
        options_frame = ttk.Frame(self.brute_force_tab)
        options_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(options_frame, text="Max Shift:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.max_shift = ttk.Spinbox(options_frame, from_=1, to=50, width=5)
        self.max_shift.set(26)
        self.max_shift.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        button_frame = ttk.Frame(self.brute_force_tab)
        button_frame.pack(fill='x', padx=10, pady=5)
        
        brute_force_btn = ttk.Button(button_frame, text="Brute Force Decrypt", command=self.perform_brute_force)
        brute_force_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(button_frame, text="Clear", command=lambda: self.brute_force_input.delete(1.0, tk.END))
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Results frame
        results_frame = ttk.LabelFrame(self.brute_force_tab, text="Possible Decryptions", padding=10)
        results_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create treeview for results
        columns = ('shift', 'text')
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=10)
        
        self.results_tree.heading('shift', text='Shift Value')
        self.results_tree.heading('text', text='Decrypted Text')
        
        self.results_tree.column('shift', width=100, anchor='center')
        self.results_tree.column('text', width=500, anchor='w')
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.results_tree.bind('<<TreeviewSelect>>', self.on_result_select)
    
    def setup_settings_tab(self):
        settings_frame = ttk.Frame(self.settings_tab)
        settings_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        ttk.Label(settings_frame, text="Alphabet:", font=('Arial', 11, 'bold')).grid(row=0, column=0, sticky='w', pady=10)
        
        self.alphabet_var = tk.StringVar(value=self.cipher.current_alphabet)
        alphabets = self.cipher.get_available_alphabets()
        
        for i, alphabet in enumerate(alphabets, 1):
            rb = ttk.Radiobutton(settings_frame, text=alphabet.capitalize(), 
                                variable=self.alphabet_var, value=alphabet,
                                command=self.change_alphabet)
            rb.grid(row=i, column=0, sticky='w', pady=2)
        
        # Additional settings can be added here
        ttk.Separator(settings_frame, orient='horizontal').grid(row=10, column=0, sticky='ew', pady=20)
        
        ttk.Label(settings_frame, text="Additional Options:", font=('Arial', 11, 'bold')).grid(row=11, column=0, sticky='w', pady=10)
        
        self.preserve_case = tk.BooleanVar(value=True)
        case_cb = ttk.Checkbutton(settings_frame, text="Preserve letter case", 
                                 variable=self.preserve_case)
        case_cb.grid(row=12, column=0, sticky='w', pady=2)
        
        self.preserve_non_alpha = tk.BooleanVar(value=True)
        non_alpha_cb = ttk.Checkbutton(settings_frame, text="Preserve non-alphabetic characters", 
                                      variable=self.preserve_non_alpha)
        non_alpha_cb.grid(row=13, column=0, sticky='w', pady=2)
    
    def change_alphabet(self):
        """Change the alphabet used for encryption/decryption."""
        self.cipher.set_alphabet(self.alphabet_var.get())
        self.status_var.set(f"Alphabet changed to {self.alphabet_var.get()}")
    
    def perform_encryption(self):
        """Encrypt the input text."""
        text = self.encrypt_input.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter some text to encrypt.")
            return
        
        try:
            shift = int(self.encrypt_shift.get())
            encrypted = self.cipher.encrypt(text, shift, 
                                          self.preserve_case.get(), 
                                          self.preserve_non_alpha.get())
            
            self.encrypt_output.config(state=tk.NORMAL)
            self.encrypt_output.delete(1.0, tk.END)
            self.encrypt_output.insert(1.0, encrypted)
            self.encrypt_output.config(state=tk.DISABLED)
            
            self.status_var.set(f"Text encrypted with shift {shift}")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid shift value.")
    
    def perform_decryption(self):
        """Decrypt the input text."""
        text = self.decrypt_input.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter some text to decrypt.")
            return
        
        try:
            shift = int(self.decrypt_shift.get())
            decrypted = self.cipher.decrypt(text, shift, 
                                          self.preserve_case.get(), 
                                          self.preserve_non_alpha.get())
            
            self.decrypt_output.config(state=tk.NORMAL)
            self.decrypt_output.delete(1.0, tk.END)
            self.decrypt_output.insert(1.0, decrypted)
            self.decrypt_output.config(state=tk.DISABLED)
            
            self.status_var.set(f"Text decrypted with shift {shift}")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid shift value.")
    
    def perform_brute_force(self):
        """Perform brute force decryption."""
        text = self.brute_force_input.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter some text to decrypt.")
            return
        
        try:
            max_shift = int(self.max_shift.get())
            results = self.cipher.brute_force_decrypt(text, max_shift)
            
            # Clear previous results
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            
            # Add new results
            for shift, decrypted in results.items():
                # Shorten long texts for display
                display_text = decrypted
                if len(display_text) > 100:
                    display_text = display_text[:100] + "..."
                
                self.results_tree.insert('', tk.END, values=(shift, display_text), tags=(decrypted,))
            
            self.status_var.set(f"Brute force completed with {max_shift} shifts")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid max shift value.")
    
    def on_result_select(self, event):
        """Handle selection of a brute force result."""
        selected = self.results_tree.selection()
        if selected:
            decrypted = self.results_tree.item(selected[0], 'tags')[0]
            messagebox.showinfo("Full Text", decrypted)
    
    def copy_encrypted(self):
        """Copy encrypted text to clipboard."""
        text = self.encrypt_output.get(1.0, tk.END).strip()
        if text:
            pyperclip.copy(text)
            self.status_var.set("Encrypted text copied to clipboard")
        else:
            messagebox.showwarning("Copy Error", "No encrypted text to copy.")
    
    def copy_decrypted(self):
        """Copy decrypted text to clipboard."""
        text = self.decrypt_output.get(1.0, tk.END).strip()
        if text:
            pyperclip.copy(text)
            self.status_var.set("Decrypted text copied to clipboard")
        else:
            messagebox.showwarning("Copy Error", "No decrypted text to copy.")