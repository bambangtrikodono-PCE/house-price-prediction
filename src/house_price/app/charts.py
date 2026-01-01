"""
Module for Analytics Charts using Matplotlib embedded in PyQt6.
"""
from PyQt6.QtWidgets import QVBoxLayout, QWidget
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
import numpy as np
from src.house_price.core.generator import generate_market_data

class MarketScatterChart(FigureCanvasQTAgg):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        # 1. Dark Theme for Matplotlib
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.fig.patch.set_facecolor('#020617') # Match App Background
        
        self.axes = self.fig.add_subplot(111)
        self.axes.set_facecolor('#0f172a')
        
        # Style the axes
        self.axes.tick_params(colors='white', which='both')
        self.axes.spines['bottom'].set_color('white')
        self.axes.spines['top'].set_color('white') 
        self.axes.spines['left'].set_color('white')
        self.axes.spines['right'].set_color('white')
        self.axes.xaxis.label.set_color('white')
        self.axes.yaxis.label.set_color('white')
        self.axes.title.set_color('white')
        
        super(MarketScatterChart, self).__init__(self.fig)
        self.parent = parent
        
        # Generate some dummy market data once
        self.market_df = generate_market_data(n_samples=200)

    def plot_market_position(self, my_price_juta):
        """
        Plots the market distribution and highlights the user's estimated price.
        """
        self.axes.clear()
        
        # 1. Scatter Plot of Market Data (Price vs Land Area)
        # We assume X=Land Area, Y=Price
        x_data = self.market_df['land_area']
        y_data = self.market_df['price']
        
        self.axes.scatter(x_data, y_data, alpha=0.5, c='#38bdf8', s=10, label='Market Data')
        
        # 2. Add Trend Line (Regression)
        z = np.polyfit(x_data, y_data, 1)
        p = np.poly1d(z)
        self.axes.plot(x_data, p(x_data), "r--", alpha=0.6, label='Trend Line')
        
        # 3. Highlight User Position
        # We need to find roughly where this price sits. 
        # Since we don't have exact 'Land Area' passed here conveniently without refactoring,
        # we will just plot a Horizontal Line for the User's Price to show "Price Tier"
        self.axes.axhline(y=my_price_juta, color='#22c55e', linewidth=2, linestyle='-', label='Your Project')
        
        self.axes.set_title("Market Price Distribution (Ngamprah)")
        self.axes.set_xlabel("Land Area (m²)")
        self.axes.set_ylabel("Price (Millions IDR)")
        self.axes.legend()
        self.axes.grid(True, linestyle=':', alpha=0.3)
        
        self.draw()
