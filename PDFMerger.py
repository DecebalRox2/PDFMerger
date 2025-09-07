from PyPDF2 import PdfMerger
import tkinter as tk
from tkinter import filedialog, messagebox

class DragDropListbox(tk.Listbox):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.bind('<Button-1>', self.start_drag)
        self.bind('<B1-Motion>', self.do_drag)
        self.bind('<ButtonRelease-1>', self.stop_drag)
        self.drag_data = {"index": None}

    def start_drag(self, event):
        # Get the index of the item to drag
        self.drag_data["index"] = self.nearest(event.y)

    def do_drag(self, event):
        # Highlight the item under the cursor
        self.selection_clear(0, tk.END)
        self.selection_set(self.nearest(event.y))

    def stop_drag(self, event):
        # Get the target index and move the item
        target_index = self.nearest(event.y)
        source_index = self.drag_data["index"]

        if source_index != target_index:
            item = self.get(source_index)
            self.delete(source_index)
            self.insert(target_index, item)

        self.drag_data["index"] = None


class PDFMergerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("800x400")
        self.root.configure(bg = "#989292")

        self.pdf_files = []

        self.create_widgets()
    
    def add_pdfs(self):
        files = filedialog.askopenfilenames(filetypes = [("PDF Files", ".pdf")], title = "Select PDF Files")
        for file in files:
            if file not in self.pdf_files:
                self.pdf_files.append(file.split("/")[-1])
                self.listbox.insert(tk.END, file.split("/")[-1])
    
    def remove_pdfs(self):
        selected_indices = self.listbox.curselection()
        for index in reversed(selected_indices):
            self.pdf_files.pop(index)
            self.listbox.delete(index)

    def merge_pdfs(self):
        if not self.pdf_files:
            messagebox.showwarning("No files selected", "Please add at least two PDF files for merging")
            return
        
        save_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", ".pdf")], title = "Save Merged PDF As")

        if not save_path:
            return

        try:
            merger = PdfMerger()
            for pdf_file in self.pdf_files:
                merger.append(pdf_file)
            merger.write(save_path)
            merger.close()

            messagebox.showinfo(title = None, message = "Successfully merged PDFs!")
        
        except Exception as e:
            messagebox.showerror("Error!", f"An error occurred while merging the provided PDFs:\n{e}")

    def create_widgets(self):
        title_label = tk.Label(self.root, text = "PDF Merger", font=("Arial", 20), bg="#989292", fg="#000000")
        title_label.pack(pady=10)

        self.listbox = DragDropListbox(self.root, selectmode=tk.SINGLE, width=50, height=10, font = ("Arial", 12))
        self.listbox.pack(pady = 10)

        button_frame = tk.Frame(self.root, bg = "#989292")
        button_frame.pack(pady=10)

        add_pdfs_button = tk.Button(button_frame, text = "Add Files", command = self.add_pdfs, bg = "#0B16E2", fg = "black", 
                                    font = ("Arial", 20), padx = 10, pady = 5)
        add_pdfs_button.pack(side = "left", padx = 5)

        remove_pdfs_button = tk.Button(button_frame, text = "Remove Files", command = self.remove_pdfs, bg = "#F30A0A", fg = "black", 
                                    font = ("Arial", 20), padx = 10, pady = 5)
        remove_pdfs_button.pack(side = "left", padx = 5)

        merge_pdfs_button = tk.Button(button_frame, text = "Merge Files", command = self.merge_pdfs, bg = "#22EF0B", fg = "black", 
                                    font = ("Arial", 20), padx = 10, pady = 5)
        merge_pdfs_button.pack(padx = 5)


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerApp(root) 
    root.mainloop()







