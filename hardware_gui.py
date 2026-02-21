import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QLabel, QFrame, QGridLayout, QSpacerItem, QSizePolicy, QScrollArea)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from hardware_info import HardwareInfo


class HardwareWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.hw = HardwareInfo()
        self.init_ui()
        self.refresh_info()
    
    def init_ui(self):
        self.setWindowTitle("硬件信息")
        self.setMinimumSize(900, 650)
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1E88E5, stop:1 #42A5F5);
            }
            QWidget#centralWidget {
                background: transparent;
            }
            QLabel#titleLabel {
                color: #FFFFFF;
                font-size: 28px;
                font-weight: bold;
                font-family: "SimHei", "Microsoft YaHei";
                padding: 15px 0;
            }
            QFrame#detailFrame {
                background: transparent;
            }
            QLabel#detailLabel {
                color: #B0BEC5;
                font-size: 17px;
                font-family: "SimSun", "NSimSun";
                padding: 10px 15px 10px 5px;
            }
            QLabel#detailValue {
                color: #FFFFFF;
                font-size: 17px;
                font-family: "Times New Roman", "SimSun", "NSimSun";
                padding: 10px 5px;
            }
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollBar:vertical {
                background: rgba(255, 255, 255, 0.1);
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background: rgba(255, 255, 255, 0.3);
                border-radius: 6px;
            }
            QScrollBar::handle:vertical:hover {
                background: rgba(255, 255, 255, 0.5);
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(35, 25, 35, 25)
        main_layout.setSpacing(15)
        
        title_label = QLabel("硬件信息")
        title_label.setObjectName("titleLabel")
        main_layout.addWidget(title_label)
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.setSpacing(0)
        
        detail_frame = QFrame()
        detail_frame.setObjectName("detailFrame")
        detail_frame.setStyleSheet("background: transparent;")
        detail_layout = QGridLayout(detail_frame)
        detail_layout.setContentsMargins(10, 10, 10, 10)
        detail_layout.setSpacing(12)
        detail_layout.setColumnStretch(1, 1)
        detail_layout.setColumnMinimumWidth(0, 100)
        
        self.detail_items = [
            ("处理器:", "cpu"),
            ("主板:", "motherboard"),
            ("内存:", "memory"),
            ("显卡:", "gpu"),
            ("显示器:", "monitor"),
            ("磁盘:", "disk"),
            ("声卡:", "audio"),
            ("网卡:", "network"),
            ("系统:", "system"),
        ]
        
        self.value_labels = {}
        for i, (label_text, key) in enumerate(self.detail_items):
            label = QLabel(label_text)
            label.setObjectName("detailLabel")
            label.setAlignment(Qt.AlignRight | Qt.AlignTop)
            label.setStyleSheet("background: transparent;")
            
            value = QLabel("加载中...")
            value.setObjectName("detailValue")
            value.setWordWrap(True)
            value.setTextInteractionFlags(Qt.TextSelectableByMouse)
            value.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
            value.setStyleSheet("background: transparent;")
            
            self.value_labels[key] = value
            
            detail_layout.addWidget(label, i, 0, Qt.AlignRight | Qt.AlignTop)
            detail_layout.addWidget(value, i, 1)
        
        detail_layout.addItem(QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding), 
                            len(self.detail_items), 0, 1, 2)
        
        scroll_layout.addWidget(detail_frame)
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
    
    def refresh_info(self):
        info = self.hw.get_all_info()
        
        self.value_labels['cpu'].setText(info['cpu'])
        self.value_labels['motherboard'].setText(info['motherboard'])
        self.value_labels['memory'].setText(info['memory'])
        self.value_labels['gpu'].setText(info['gpu'])
        self.value_labels['monitor'].setText(info['monitor'])
        self.value_labels['disk'].setText(info['disk'])
        self.value_labels['audio'].setText(info['audio'])
        self.value_labels['network'].setText(info['network'])
        self.value_labels['system'].setText(info['system'])
        
        self.adjustSize()


def main():
    app = QApplication(sys.argv)
    
    font = QFont("SimSun", 10)
    font.setStyleHint(QFont.Serif)
    app.setFont(font)
    
    window = HardwareWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
