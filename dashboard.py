"""
Nama: Yudhi Fajar Pratama
NIM: F1D02310142
Tugas 6 - Visualisasi Data
"""

import sys
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QComboBox, QLabel,
    QFileDialog, QHeaderView, QTabWidget, QGroupBox
)
from PySide6.QtCore import Qt

class MinitDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Supermarket Sales Dashboard - Tugas 6")
        self.resize(1200, 800)
        
        self.data_file = "supermarket_sales.csv"
        self.df = None
        self.filtered_df = None
        
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header / Controls
        ctrl_layout = QHBoxLayout()
        
        ctrl_layout.addWidget(QLabel("Filter Branch:"))
        self.branch_filter = QComboBox()
        self.branch_filter.currentIndexChanged.connect(self.apply_filter)
        ctrl_layout.addWidget(self.branch_filter)
        
        self.btn_refresh = QPushButton("Refresh Data")
        self.btn_refresh.clicked.connect(self.load_data)
        ctrl_layout.addWidget(self.btn_refresh)
        
        self.btn_export = QPushButton("Export Chart to PNG")
        self.btn_export.clicked.connect(self.export_chart)
        ctrl_layout.addWidget(self.btn_export)
        
        main_layout.addLayout(ctrl_layout)
        
        # Tabs for Table and Charts
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Tab 1: Raw Data
        self.table_tab = QWidget()
        table_layout = QVBoxLayout(self.table_tab)
        self.table = QTableWidget()
        table_layout.addWidget(self.table)
        self.tabs.addTab(self.table_tab, "Raw Data")
        
        # Tab 2: Visualizations
        self.viz_tab = QWidget()
        viz_layout = QHBoxLayout(self.viz_tab)
        
        # Chart 1 Container
        chart1_box = QGroupBox("Sales by Product Line")
        chart1_layout = QVBoxLayout(chart1_box)
        self.figure1 = Figure(figsize=(5, 4), dpi=100)
        self.canvas1 = FigureCanvas(self.figure1)
        chart1_layout.addWidget(self.canvas1)
        viz_layout.addWidget(chart1_box)
        
        # Chart 2 Container
        chart2_box = QGroupBox("Sales by City")
        chart2_layout = QVBoxLayout(chart2_box)
        self.figure2 = Figure(figsize=(5, 4), dpi=100)
        self.canvas2 = FigureCanvas(self.figure2)
        chart2_layout.addWidget(self.canvas2)
        viz_layout.addWidget(chart2_box)
        
        self.tabs.addTab(self.viz_tab, "Visualizations")
        
        # Summary Status
        self.summary_label = QLabel("Summary: -")
        main_layout.addWidget(self.summary_label)

    def load_data(self):
        try:
            self.df = pd.read_csv(self.data_file)
            # Standardize column names if needed, but here we assume the CSV is correct
            
            # Update Filter Options
            current_branch = self.branch_filter.currentText()
            self.branch_filter.blockSignals(True)
            self.branch_filter.clear()
            self.branch_filter.addItem("All")
            self.branch_filter.addItems(sorted(self.df['Branch'].unique()))
            idx = self.branch_filter.findText(current_branch)
            if idx >= 0: self.branch_filter.setCurrentIndex(idx)
            self.branch_filter.blockSignals(False)
            
            self.apply_filter()
        except Exception as e:
            print(f"Error loading data: {e}")

    def apply_filter(self):
        if self.df is None: return
        
        branch = self.branch_filter.currentText()
        if branch == "All":
            self.filtered_df = self.df.copy()
        else:
            self.filtered_df = self.df[self.df['Branch'] == branch].copy()
            
        self.update_table()
        self.update_charts()
        self.update_summary()

    def update_table(self):
        df_display = self.filtered_df.head(100) # Limit to 100 for performance
        self.table.setRowCount(df_display.shape[0])
        self.table.setColumnCount(df_display.shape[1])
        self.table.setHorizontalHeaderLabels(df_display.columns)
        
        for i in range(df_display.shape[0]):
            for j in range(df_display.shape[1]):
                self.table.setItem(i, j, QTableWidgetItem(str(df_display.iloc[i, j])))
        
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)

    def update_charts(self):
        # Chart 1: Total Sales by Product Line
        self.figure1.clear()
        ax1 = self.figure1.add_subplot(111)
        sales_by_product = self.filtered_df.groupby('Product line')['Total'].sum().sort_values()
        sales_by_product.plot(kind='barh', ax=ax1, color='skyblue')
        ax1.set_title("Total Sales by Product Line")
        ax1.set_xlabel("Total Sales")
        self.figure1.tight_layout()
        self.canvas1.draw()
        
        # Chart 2: Total Sales by City
        self.figure2.clear()
        ax2 = self.figure2.add_subplot(111)
        sales_by_city = self.filtered_df.groupby('City')['Total'].sum()
        sales_by_city.plot(kind='pie', ax=ax2, autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99'])
        ax2.set_title("Sales Distribution by City")
        ax2.set_ylabel("")
        self.figure2.tight_layout()
        self.canvas2.draw()

    def update_summary(self):
        total_sales = self.filtered_df['Total'].sum()
        avg_rating = self.filtered_df['Rating'].mean()
        count = self.filtered_df.shape[0]
        self.summary_label.setText(
            f"Summary: Total Transactions: {count} | Total Sales: ${total_sales:,.2f} | Average Rating: {avg_rating:.2f}"
        )

    def export_chart(self):
        # Exports the currently visible chart or just both
        path, _ = QFileDialog.getSaveFileName(self, "Save Chart", "", "PNG Files (*.png)")
        if path:
            if self.tabs.currentIndex() == 1:
                # Save both or choose? Let's just save the product line chart for simplicity or ask.
                # Here we save a composite of the viz_tab if possible, or just the first figure.
                self.figure1.savefig(path)
                print(f"Chart saved to {path}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Set a clean style
    app.setStyle("Fusion")
    
    window = MinitDashboard()
    window.show()
    sys.exit(app.exec())
