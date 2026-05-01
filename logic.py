from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from gui import *
from television import *

class Logic(QMainWindow, Ui_tv_remote_window):
    OFF_IMAGE = 'tv_off.png'
    CHANNEL_IMAGES = {0: 'channel_0.png', 1: 'channel_1.png', 2: 'channel_2.png', 3: 'channel_3.png'}

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        #Create the TV (model) to start in off mode
        self.tv = Television()

        #scale images to text label
        self.screen_label.setScaledContents(True)

        #Connect buttons to controller methods
        self.power_button.clicked.connect(self.press_power)
        self.mute_button.clicked.connect(self.press_mute)
        self.channel_up_button.clicked.connect(self.press_channel_up)
        self.channel_down_button.clicked.connect(self.press_channel_down)
        self.volume_up_button.clicked.connect(self.press_volume_up)
        self.volume_down_button.clicked.connect(self.press_volume_down)

        #set TV display to off
        self.refresh_display()

    def refresh_display(self):
        #Update the status of the text, screen image, and buttons
        tv_status = str(self.tv)
        powered_on = 'Power = True' in tv_status

        if powered_on:
            channel = self.current_channel()
            channel_icon = self.CHANNEL_IMAGES.get(channel, self.OFF_IMAGE)
        else:
            channel_icon = self.OFF_IMAGE

        #update text labels according to inputs
        self.display_status_label.setText(tv_status)

        #Load the images onto the "screen" (sourced from documentation included in submission comments)
        pixmap = QPixmap(channel_icon)
        self.screen_label.setPixmap(pixmap)

        #Disable controls when TV is off
        self.mute_button.setEnabled(powered_on)
        self.channel_up_button.setEnabled(powered_on)
        self.channel_down_button.setEnabled(powered_on)
        self.volume_up_button.setEnabled(powered_on)
        self.volume_down_button.setEnabled(powered_on)

    def current_channel(self):
        #Get the current channel via parsing out the channel number

        text = str(self.tv)
        parts = text.split(',')

        channel_part = parts[1].strip()
        return int(channel_part.split('=')[1].strip())

    def press_power(self):
        self.tv.power()
        self.refresh_display()

    def press_mute(self):
        self.tv.mute()
        self.refresh_display()

    def press_channel_up(self):
        self.tv.channel_up()
        self.refresh_display()

    def press_channel_down(self):
        self.tv.channel_down()
        self.refresh_display()

    def press_volume_up(self):
        self.tv.volume_up()
        self.refresh_display()

    def press_volume_down(self):
        self.tv.volume_down()
        self.refresh_display()

