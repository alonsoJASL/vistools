import sys
import numpy as np
import SimpleITK as sitk
from PyQt5.QtWidgets import QMainWindow, QPushButton, QToolBar, QVBoxLayout, QWidget, QSlider
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.colors import ListedColormap
import matplotlib.pyplot as plt
from PyQt5.QtCore import Qt

ZERO_VALUE = 0
MAX_VALUE = 255

class ImageViewer(QMainWindow):
    def __init__(self, image, parent=None):
        super(ImageViewer, self).__init__(parent)

        self.image = image
        self.axes_order = (0, 1, 2)
        self.max_value = np.max(sitk.GetArrayFromImage(self.image))
        self.middle_slice = self.image.GetDepth() // 2

        self.initUI()
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Left:
            self.slider.setValue(self.slider.value() - 1)
        elif event.key() == Qt.Key_Right:
            self.slider.setValue(self.slider.value() + 1)

    def initUI(self):
        self.setWindowTitle('SimpleITK Image Viewer')

        self.fig = Figure()
        self.canvas = FigureCanvas(self.fig)
        self.ax = self.fig.add_subplot(111)

        self.slider = QSlider(Qt.Horizontal, self)
        self.slider.setMinimum(0)
        self.slider.setMaximum(self.image.GetDepth() - 1)
        self.slider.setValue(0)
        self.slider.valueChanged.connect(self.update_slice)

        self.swap_axes_button = QPushButton('Swap Axes', self)
        self.swap_axes_button.clicked.connect(self.swap_axes)

        # Create a QToolBar object
        self.toolbar = QToolBar(self)
        self.toolbar.addWidget(self.swap_axes_button)
        self.addToolBar(self.toolbar)

        # Create a QVBoxLayout
        layout = QVBoxLayout()
        # Add the canvas and the slider to the layout
        layout.addWidget(self.canvas)
        layout.addWidget(self.slider)

        # Create a QWidget to hold the layout
        widget = QWidget()
        widget.setLayout(layout)

        self.setCentralWidget(widget)
        
        self.update_slice(self.middle_slice)
        self.slider.setValue(self.middle_slice)

    def update_slice(self, value):
        slice_index = int(value)
        slice_array = sitk.GetArrayFromImage(self.image[:, :, slice_index])
        self.ax.imshow(slice_array, cmap=self.get_colours(), vmin=ZERO_VALUE, vmax=self.max_value)
        self.canvas.draw()

    def swap_axes(self):
        self.axes_order = np.roll(self.axes_order, 1)
        self.update_slice(self.slider.value())

    def get_colours(self) -> ListedColormap : 
        # Define the colors for each value
        reds = plt.cm.Reds(np.linspace(0, 1, 14))
        greens = plt.cm.Greens(np.linspace(0, 1, 7))
        blues = plt.cm.Blues(np.linspace(0, 1, 27))

        colors = ['black'] + list(reds) + ['black'] * (101 - 15) + list(greens) + ['black'] * (201 - 108) + list(blues) + ['black'] * (256 - 228)

        # Create the colormap
        cmap = ListedColormap(colors)

        return cmap