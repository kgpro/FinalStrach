


from PyQt6.QtWidgets import QWidget,QApplication ,QPushButton,QLabel ,QStackedWidget,QVBoxLayout

from PyQt6.QtCore    import  Qt , QPoint,QTimer,QPropertyAnimation,QEasingCurve

from PyQt6.QtGui     import QFont ,QMouseEvent



import sys   
import json
from datetime import datetime


class DraggableWidget(QWidget):

    def __init__(self):
        super().__init__()

        self._dragging = False
        self._drag_offset = QPoint()

    def mousePressEvent(self, event):

        if event.button() == Qt.MouseButton.LeftButton:

            self._dragging = True

            self._drag_offset = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

            event.accept()

    def mouseMoveEvent(self, event):

        if self._dragging:

            self.window().move(
                event.globalPosition().toPoint()
                - self._drag_offset
            )

            event.accept()

    def mouseReleaseEvent(self, event):

        self._dragging = False

        event.accept()





class GoalCard(QWidget):
    
    def __init__(self,title:str,time:str):
        
        super().__init__()
        
        self.setObjectName("goalCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        layout = QVBoxLayout()
        
        font = QFont()
        
        font.setPointSize(18)   # Try 18-24
        
        font.setBold(True)
        
        self.title_label = QLabel(title)
        
        self.title_label.setFont(font)
        
        font.setPointSize(14)   # Try 18-24
        
        # font.setBold(False)
        
        self.time_label = QLabel(time)
        
        self.time_label.setFont(font)
        
        
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
         
         
        self.title_label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )

        self.time_label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )

        layout.addWidget(
        self.title_label,
        alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.time_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
        
        layout.setContentsMargins(3 , 3, 3, 3)
        layout.setSpacing(0)

        # remove addStretch() 
        
        
        self.setLayout(layout)
        
        self.setStyleSheet("""
                            QWidget#goalCard {
                                background-color:rgba(255,255,255, 0.2);
                                border-radius: 15px;
                                border: 0.5px solid black;
                                border-radius: 15px;
                            }
                            
                            QLabel{
                                color:balck;
                                font-family: "Segoe UI";
                            }
                             
                             """)  
        
   
          
        
class Window(DraggableWidget):
    
    def __init__(self):
        
        super().__init__()
        
        self.setup_win()
        
        self.goals_data = self.load_widget_data()
        
        self.cards = {}
        
        self.setup_layout()
        
        self.dragging = False
        
        self.drag_position = QPoint()
        
           
        
    def setup_win(self) :
        
        
        self.setWindowFlags( 
                           Qt.WindowType.FramelessWindowHint 
                           | 
                           Qt.WindowType.WindowStaysOnTopHint 
                           )
        
        
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.resize(250, 120)
        
     
        
    def setup_layout(self):
        
        layout = QVBoxLayout()
        
        layout.setSpacing(0)
        
        
        self.stack = QStackedWidget()
        
        # add pages to the stack 
        
        for goal in  self.goals_data["goals"] :
            
            
            card = GoalCard(goal["title"],self.count_time(goal["deadline"]))
            
            self.cards[goal["title"]] = card
            
            self.stack.addWidget(card)
            
        layout.addWidget(self.stack)
        
        self.setLayout(layout)
            
                         
    def load_widget_data(self):
        
        with open("data.json" ,"r")  as file :
            
            return json.load(file)
        
            
              
    def count_time(self , target ):
        
        now = datetime.now()
        
        target = datetime.strptime(
            target,
            "%d/%m/%Y"
        )
        
        remaining = target - now
        
        days = remaining.days
        
        total_seconds = remaining.seconds
        
        
        hours = total_seconds // 3600

        minutes = (
            total_seconds % 3600
        ) // 60
        
        seconds = total_seconds % 60 
        
        return f"{days} Days {hours} Hours {minutes}:{seconds} Minutes"
         
        
    
        
    
        
        
def run() :
    
    app = QApplication(sys.argv)

    window = Window()

    window.show()

    sys.exit(app.exec())   
        
        
run()       
        
        
        
             
    
           