


from PyQt6.QtWidgets import QWidget, QApplication ,QPushButton,QLabel ,QStackedWidget,QVBoxLayout ,QHBoxLayout

from PyQt6.QtCore    import  Qt , QPoint,QTimer,QPropertyAnimation,QEasingCurve, QSize

from PyQt6.QtGui     import QFont ,QMouseEvent , QIcon 

from utils           import  count_time , load_widget_data


import sys  


         

class DraggableWidget(QWidget):
    
    """
    class which provide custome draging features to widgets made inhariting it 
    """
    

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
    
    """
    
    class to create a card from data provided
    so diffrent objects can create diffrent cards 
    
    card:----------------------
    
          title                          # verticle  layout 
          
          time streaming
          
        ------------------------
    
    """
    
    def __init__(self,title:str,time:str):
        
        super().__init__()
        
        # object name is used by Qt StyleSheet (#goalCard selector)
        self.setObjectName("goalCard")
        
        # allows stylesheet background to be painted on this custom widget
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        # main vertical layout of the card
        layout = QVBoxLayout()  
        
        font = QFont()
        
        font.setPointSize(18)   
        
        font.setBold(True)
        
        self.title_label = QLabel(title)
        
        self.title_label.setFont(font)
        
        font.setPointSize(14)  
        
       
        
        self.time_label = QLabel(time)
        
        self.time_label.setFont(font)
        
        
        
        # center allingnment of text 
        
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
         
         
         
         # making widgets translucent 
         
        self.title_label.setAttribute(  Qt.WidgetAttribute.WA_TransparentForMouseEvents )

        self.time_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        """
        
        adding widgets to the layout card with center allignment of time and titlke widgets 
        
        """
        layout.addWidget(
        self.title_label,
        alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.time_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
        
        
        
        #----------------------------styling----------------------------------
        
        # inner spacing between widget border and child widgets
        layout.setContentsMargins(3 , 3, 3, 3)
        
        # remove default spacing between title and countdown label
        layout.setSpacing(0)

        # remove addStretch() 
        
        
        self.setLayout(layout)
        
        self.setStyleSheet(
            """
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
                             
            """
                             )  
        
   
   
class Chorosel(QStackedWidget):
    
    
    """
    chorosel providing basic methods related to card streming 
    
    methods like next,previous, time update 
    """
    
    
    def __init__(self):
        
        super().__init__()
        
        # stores current visible card (QStackedWidget also keeps this internally)    
        self.current_index=0
            
       
        
    
    def next_card(self):
       
       self.total_cards = self.count()
       
        
       index= (self.currentIndex()+1) % self.total_cards
       
       # setting next card 
       
       self.setCurrentIndex(index)
       
       self.current_index = index
       
       
    def previous_card(self) :
        
        self.total_cards = self.count()
        
        index = (self.currentIndex()+self.total_cards-1) % self.total_cards
        
        self.setCurrentIndex(index)
        
        self.current_index = index
        
        
    def goToIndex(self,index):
        
        self.total_cards=self.count()
        
        if index<self.total_cards:
            
            self.setCurrentIndex(index)
            
            self.current_index = index
            
            
                
    def update_time(self):
        
        card = self.currentWidget()
        
        deadline = card.deadline
        
        new_time = count_time(deadline)
        
        # QLabel automatically repaints after setText(), no update() needed
        card.time_label.setText(new_time)
        
        
    
          
    # def add_card(card):
        
    #     pass
    
    # def delete_card(card:GoalCard):
        
    #     pass  
        
        
# class Setting(Chorosel):
     
     
#      def __init__(self):
     
     
 
class rotateAndStream():
    
    def __init__(self,stack):
        
        # keep reference to carousel so timers can control it
        
        self.chorosel = stack
        
        self.rotate_cards()
        
        self.stream_time()
        
             
        
    def rotate_cards(self):
        
        # if self.total_cards>0 :
        
        # parenting timer to carousel lets Qt destroy it automatically
        self.chorosel_timer = QTimer(self.chorosel)
        
        
        # every timeout rotates to next goal card
        self.chorosel_timer.timeout.connect(self.chorosel.next_card)
        
        self.chorosel_timer.start(10000)
     
        
    def update_time(self):
    
        card = self.chorosel.currentWidget()

        deadline = card.deadline

        new_time = count_time(deadline)

        card.time_label.setText(new_time)
           
         

    def stream_time(self):  
        
        
        # separate timer responsible only for countdown updates
        self.streaming_timer= QTimer(self.chorosel)
        
        self.streaming_timer.timeout.connect(self.update_time)
        
        self.streaming_timer.start(500)
        
         
    def reset_rotation_timer(self):
        
        # calling start() again automatically restarts the timer countdown
        self.chorosel_timer.start(10000)
             
        
class Window(DraggableWidget):
    
    def __init__(self):
        
        super().__init__()
        
        self.setup_win()
        
        # load goals from json before building UI
        self.goals_data = load_widget_data()
        
        
        self.setup_layout()
        
        self.dragging = False
        
        self.drag_position = QPoint()
        
        
        
                
        
    def setup_win(self) :
        
        
        self.setWindowFlags(  Qt.WindowType.FramelessWindowHint  |   Qt.WindowType.WindowStaysOnTopHint )                   
        
        
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.resize(250, 150)
        
    
        
    def setup_layout(self):
        '''
        main layout setup method which setup 
        all widgets into a layout and then further to main window
        
        '''
        # root layout of the floating widget
        layout = QVBoxLayout()
        
        layout.setSpacing(0) # making sure it wont eat extra spacess
        
        self.stack = self.setup_Chorosel() # initialize carousel with all goal cards
        
        layout.addWidget(self.stack) 
        
        # keep controller reference alive, otherwise timers may be garbage collected
        self.rotationController=rotateAndStream(self.stack)
        
        self.setup_Navigation()
        
        layout.addLayout(self.nav_box)
        
        self.setLayout(layout)
        
    
    
    
    def setup_Chorosel(self):    
             
        '''
        initializing stackedwidget with chorosel  class so it inharite the those methods like 
        next,previous and time calculations 
        
        '''
        stack = Chorosel() 
        
        # add pages to the stack initially
        
        for goal in  self.goals_data["goals"] :
            
            deadline=goal["deadline"]
            
            card = GoalCard(goal["title"],count_time(deadline))
            
            
            # attach deadline directly to card for easy countdown updates
            card.deadline = deadline
            
            # every GoalCard becomes one page inside QStackedWidget
            stack.addWidget(card)
        
        return  stack
    
            
    def setup_Navigation(self)  :
        
        # crete and return the whole widget with nav buttons with nav dots 
        
        self.nav_box = QHBoxLayout()  # navigation row : previous button | dots | next button
        
        self.nav_box.setSpacing(10)
        
        # left button  
        
        left_button = QPushButton()
        
        left_button.setIcon(QIcon("images/left_nav.png"))
        
        left_button.setIconSize(QSize(20, 20))
        
        left_button.clicked.connect(self.stack.previous_card)
        
        left_button.clicked.connect(self.rotationController.reset_rotation_timer)
        
        # right button
        
        right_button = QPushButton()
        
        right_button.setIcon(QIcon("images/right_nav.png"))
        
        right_button.setIconSize(QSize(20,20))
        
        right_button.clicked.connect(self.stack.next_card)
        
        right_button.clicked.connect(self.rotationController.reset_rotation_timer)
        
        
        # nav dots 

        dot_box = QHBoxLayout()  
        
        dot_box.setSpacing(10)
        
        print(self.stack.count())
        
        for i in range(self.stack.count()): 
              
            dot = self.create_connected_dot(i)
            
            
            dot_box.addWidget(dot)
        
        
        self.nav_box.addWidget(left_button)
        self.nav_box.addLayout(dot_box)
        self.nav_box.addWidget(right_button)
            
        
    def create_connected_dot(self,index):
        
        dot = QPushButton()   
        
        dot.index = index
        
        # print(index,dot.index)
        
        dot.clicked.connect( lambda : self.stack.goToIndex(dot.index) )
        
        dot.clicked.connect(self.rotationController.reset_rotation_timer)
        
        # add functionality and animattion 
        
        dot.setFixedSize(10,10)
        
        dot.setCheckable(True)
        
        dot.setStyleSheet("""
                    QPushButton{
                        background:#CCCCCC;
                        border-radius:7px;
                        border:none;
                    }
                """)
        
        return dot
                                                            

       
def run() :
    
    app = QApplication(sys.argv)

    window = Window()

    window.show()

    sys.exit(app.exec())   
        
        
run()       
        
        
        
             
    
           