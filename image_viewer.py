import argparse
import os
import sys
from PyQt5.QtWidgets import QApplication
from vistools.ImageViewer import ImageViewer
import SimpleITK as sitk

def main(args):
    input_image_path = args.input
    image = sitk.ReadImage(input_image_path)

    app = QApplication(sys.argv)
    viewer = ImageViewer(image)
    viewer.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    input_parser = argparse.ArgumentParser()
    input_parser.add_argument('--input', '-in', required=True, help='Path to the input image')
    args = input_parser.parse_args()

    main(args)