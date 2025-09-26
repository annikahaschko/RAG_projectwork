import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QPushButton, QTextEdit, QLabel, QListWidget, QListWidgetItem
)
from PyQt6.QtCore import Qt
from LLM import ask_mistral_with_context

class RAGApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Docu-M8")
        self.setGeometry(100, 100, 1000, 500)

        layout = QVBoxLayout()
        layout.setSpacing(10)

        self.input = QLineEdit()
        self.input.setPlaceholderText("your question …")
        self.input.setStyleSheet("padding: 8px; font-size: 14px;")
        layout.addWidget(self.input)

        self.button = QPushButton("push button to ask")
        self.button.setStyleSheet("""
                    QPushButton {
                        background-color: #4CAF50;
                        color: white;
                        padding: 6px 12px;
                        font-size: 14px;
                        border-radius: 6px;
                    }
                    QPushButton:hover {
                        background-color: #45a049;
                    }
                """)
        self.button.clicked.connect(self.ask_question)
        layout.addWidget(self.button)

        self.response_box = QTextEdit()
        self.response_box.setReadOnly(True)
        self.response_box.setStyleSheet("font-family: monospace;")
        layout.addWidget(self.response_box)

        self.links_label = QLabel("relevant documents:")
        self.links_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(self.links_label)

        self.doc_list = QListWidget()
        self.doc_list.setStyleSheet("""
            QListWidget::item {
                color: #1a0dab;
                text-decoration: underline;
                font-size: 14px;
                padding: 4px;
            }
            QListWidget::item:hover {
                background-color: #e0f0ff;
            }
        """)
        self.doc_list.setCursor(Qt.CursorShape.PointingHandCursor)

        self.doc_list.itemClicked.connect(self.open_file)
        layout.addWidget(self.doc_list)

        self.sync_button = QPushButton("synchronize files")
        self.sync_button.setStyleSheet("""
                    QPushButton {
                        background-color: #2196F3;
                        color: white;
                        padding: 6px 12px;
                        font-size: 14px;
                        border-radius: 6px;
                    }
                    QPushButton:hover {
                        background-color: #0b7dda;
                    }
                """)
        self.sync_button.clicked.connect(self.sync_files)
        layout.addWidget(self.sync_button)

        self.setLayout(layout)

    def ask_question(self):
        query = self.input.text().strip()
        if not query:
            return

        self.response_box.setPlainText("searching …")
        QApplication.processEvents()

        answer = ask_mistral_with_context(query)
        parts = answer.split("relevant documents:\n")
        main_answer = parts[0].strip()
        doc_links = parts[1].strip().split("\n") if len(parts) > 1 else []

        self.response_box.setPlainText(main_answer)
        self.doc_list.clear()
        for link in doc_links:
            item = QListWidgetItem(link.replace("- ", ""))
            self.doc_list.addItem(item)

    def open_file(self, item):
        path = item.text()
        if os.path.exists(path):
            os.system(f"open '{path}'")
        else:
            self.response_box.append(f"[error] file not found: {path}")

    def sync_files(self):
        self.response_box.setPlainText("synchronise files …")
        QApplication.processEvents()

        try:
            import updater
            updater.run_update()
            self.response_box.append("synchronized files successfully")
        except Exception as e:
            self.response_box.append(f"[error] synchronisation failed:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RAGApp()
    window.show()
    sys.exit(app.exec())
