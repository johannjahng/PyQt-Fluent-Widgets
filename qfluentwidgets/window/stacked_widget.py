# coding:utf-8
from PyQt5.QtCore import Qt, pyqtSignal, QEasingCurve
from PyQt5.QtWidgets import QFrame, QHBoxLayout, QAbstractScrollArea

from ..components.widgets.stacked_widget import PopUpAniStackedWidget, EntranceTransitionStackedWidget



class StackedWidget(QFrame):
    """ Stacked widget """

    currentChanged = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.hBoxLayout = QHBoxLayout(self)
        self.view = PopUpAniStackedWidget(self)
        self._backResolver = None

        self.hBoxLayout.setContentsMargins(0, 0, 0, 0)
        self.hBoxLayout.addWidget(self.view)

        self.view.currentChanged.connect(self.currentChanged)
        self.setAttribute(Qt.WA_StyledBackground)

    def isAnimationEnabled(self) -> bool:
        return self.view.isAnimationEnabled

    def setAnimationEnabled(self, isEnabled: bool):
        """set whether the pop animation is enabled"""
        self.view.setAnimationEnabled(isEnabled)

    def addWidget(self, widget):
        """ add widget to view """
        self.view.addWidget(widget)

    def removeWidget(self, widget):
        """ remove widget from view """
        self.view.removeWidget(widget)

    def widget(self, index: int):
        return self.view.widget(index)

    def setBackResolver(self, resolver):
        """ set the function used to decide the slide direction when `isBack` is not given

        Parameters
        ----------
        resolver: Callable[[QWidget], bool] | None
            receives the widget to be displayed and returns whether the content should slide down
        """
        self._backResolver = resolver

    def setCurrentWidget(self, widget, popOut=True, isBack=None):
        """ set current widget

        Parameters
        ----------
        widget: QWidget
            the widget to be displayed

        popOut: bool
            whether to pop out the current widget instead of popping in the next one

        isBack: bool | None
            whether the content should slide down, `None` to ask the back resolver
        """
        if isinstance(widget, QAbstractScrollArea):
            widget.verticalScrollBar().setValue(0)

        if isBack is None and self._backResolver:
            isBack = bool(self._backResolver(widget))

        if not popOut:
            self.view.setCurrentWidget(widget, duration=300, isBack=bool(isBack))
        else:
            # the popped out widget slides down by default, reverse it only when sliding up is requested
            self.view.setCurrentWidget(
                widget, True, False, 300, QEasingCurve.Type.InQuad, isBack is False)

    def setCurrentIndex(self, index, popOut=True, isBack=None):
        self.setCurrentWidget(self.view.widget(index), popOut, isBack)

    def currentIndex(self):
        return self.view.currentIndex()

    def currentWidget(self):
        return self.view.currentWidget()

    def indexOf(self, widget):
        return self.view.indexOf(widget)

    def count(self):
        return self.view.count()
