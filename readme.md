# 🎯 Goal Countdown Widget

```{=html}
<p align="center">
```
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyQt6](https://img.shields.io/badge/PyQt6-Desktop_GUI-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-blue?style=for-the-badge)

```{=html}
</p>
```
```{=html}
<p align="center">
```
A lightweight floating desktop widget built with
`<b>`{=html}PyQt6`</b>`{=html} that helps you keep your important goals
visible with a live countdown. Instead of hiding tasks inside a todo
application, the widget stays on top of your desktop and automatically
cycles through your goals.
```{=html}
</p>
```

------------------------------------------------------------------------

## ✨ Current Features

-   🎯 Displays multiple goals from a JSON file
-   ⏳ Live countdown for the currently visible goal
-   🔄 Automatic carousel rotation
-   ⏪ Manual previous/next navigation (under development)
-   🖱️ Draggable frameless window
-   📌 Always-on-top floating widget
-   🎨 Rounded glass-like card design
-   ⚡ Lightweight PyQt6 application

------------------------------------------------------------------------

## 📸 Current UI

``` text
┌────────────────────────────┐
│                            │
│        Learn Go            │
│                            │
│    17 Days 04:15:20        │
│                            │
└────────────────────────────┘
```

------------------------------------------------------------------------

# 🏗 Architecture

``` text
Window
│
├── Carousel (QStackedWidget)
│   ├── GoalCard
│   ├── GoalCard
│   └── ...
│
└── rotateAndStream
    ├── Rotation Timer
    └── Countdown Timer
```

------------------------------------------------------------------------

# 📂 Project Structure

``` text
GoalWidget/
│
├── main.py
├── utils.py
├── data.json
└── README.md
```

------------------------------------------------------------------------

# ⚙ Technologies

  Technology       Usage
  ---------------- ---------------------------
  Python           Core language
  PyQt6            Desktop GUI
  JSON             Goal storage
  QTimer           Live countdown & rotation
  QStackedWidget   Carousel implementation
  Qt StyleSheets   Widget styling

------------------------------------------------------------------------

# 🚀 How It Works

``` text
Load Goals (JSON)
        │
        ▼
Create GoalCard Widgets
        │
        ▼
Insert Into Carousel
        │
        ▼
Start Rotation Timer
        │
        ▼
Start Countdown Timer
        │
        ▼
Continuously Update Current Goal
```

------------------------------------------------------------------------

# 📄 Example data.json

``` json
{
    "goals": [
        {3
            "title": "Learn Go",
            "deadline": "01/10/2026"
        },
        {
            "title": "Python Internship",
            "deadline": "25/08/2026"
        }
    ]
}
```

------------------------------------------------------------------------

# 🚧 Roadmap

-   ✅ Floating widget
-   ✅ Goal cards
-   ✅ Live countdown
-   ✅ Auto rotation
-   🚧 Navigation buttons
-   🚧 Navigation dots
-   🚧 Slide animations
-   🚧 Settings window
-   🚧 Add/Edit/Delete goals
-   🚧 System tray support
-   🚧 Dark/Light themes

------------------------------------------------------------------------

# ▶ Running

``` bash
pip install PyQt6

python main.py
```

------------------------------------------------------------------------

# 📚 What I Learned

This project is being built to explore:

-   Custom Widgets
-   Layout Management
-   QStackedWidget
-   QTimer
-   Event Handling
-   Object-Oriented GUI Design
-   Desktop Widget Development
-   PyQt6 Architecture

------------------------------------------------------------------------

# 📌 Status

This project is currently **under active development**. Core countdown
functionality is working, while navigation, settings, animations, and
quality-of-life features are being implemented.

------------------------------------------------------------------------

```{=html}
<p align="center">
```
Built with ❤️ using Python & PyQt6

```{=html}
</p>
```
