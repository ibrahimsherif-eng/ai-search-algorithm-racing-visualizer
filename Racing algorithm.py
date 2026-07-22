import sys, time, heapq, random, json, math, copy, os
from collections import deque
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QComboBox, QSlider, QFileDialog, QMessageBox,
    QListWidget, QListWidgetItem, QDialog, QCheckBox, QDialogButtonBox,
    QTableWidget, QTableWidgetItem, QSplitter, QSizePolicy, QFrame, QGroupBox,
    QMenu, QAction, QScrollArea, QSizeGrip, QStackedWidget, QTextEdit, QTabWidget,
    QLineEdit, QSpinBox, QDoubleSpinBox, QRadioButton, QButtonGroup
)
from PyQt5.QtGui import QPainter, QColor, QIcon, QPixmap, QFont, QPen, QBrush, QLinearGradient
from PyQt5.QtCore import Qt, QRect, QTimer, QSize, pyqtSignal, QPoint

class IconButton(QPushButton):
    def __init__(self, icon_type, text="", parent=None):
        super().__init__(text, parent)
        self.icon_type = icon_type
        self.setMinimumHeight(36)
        self.setIconSize(QSize(24, 24))
        self.setStyleSheet("""
            QPushButton {
                text-align: center;
                padding: 6px 4px;
                background-color: #f0f0f0;
                border: 1px solid #cccccc;
                border-radius: 4px;
                margin: 1px;
                font-size: 10px;
                font-weight: 500;
            }
            QPushButton:hover {
                background-color: #e0e0e0;
                border: 1px solid #aaaaaa;
            }
            QPushButton:pressed {
                background-color: #d0d0d0;
            }
            QPushButton:checked {
                background-color: #c0d8ff;
                border: 2px solid #66a3ff;
            }
        """)
        self.setToolTip(text)
        self.update_icon()
        self.setCheckable(True)

    def update_icon(self):
        pix = QPixmap(24, 24)
        pix.fill(Qt.transparent)
        p = QPainter(pix)
        p.setRenderHint(QPainter.Antialiasing)
        rect = QRect(0, 0, 24, 24)
        
        if self.icon_type == "start":
            p.setBrush(QColor(80, 200, 100))
            p.setPen(Qt.NoPen)
            cx, cy = 12, 12
            points = []
            for i in range(5):
                angle = i * 2 * math.pi / 5 - math.pi / 2
                x = cx + math.cos(angle) * 8
                y = cy + math.sin(angle) * 8
                points.append(QPoint(int(x), int(y)))
            if len(points) >= 3:
                p.drawPolygon(*points)
        elif self.icon_type == "goal":
            p.setBrush(QColor(220, 100, 220))
            p.setPen(Qt.NoPen)
            p.drawEllipse(2, 2, 20, 20)
        elif self.icon_type == "wall":
            p.setBrush(QColor(50, 50, 50))
            p.setPen(Qt.NoPen)
            p.drawRect(4, 4, 16, 16)
        elif self.icon_type == "add":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(80, 120, 200))
            p.drawRect(4, 10, 16, 4)
            p.drawRect(10, 4, 4, 16)
            p.setBrush(QColor(240, 240, 240))
            p.drawRect(6, 16, 12, 6)
            poly_points = [QPoint(6, 16), QPoint(18, 16), QPoint(18, 18), 
                          QPoint(16, 18), QPoint(16, 22), QPoint(6, 22)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
        elif self.icon_type == "drag":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(120, 120, 120))
            p.drawRect(10, 2, 4, 6)
            p.drawRect(10, 16, 4, 6)
            p.drawRect(2, 10, 6, 4)
            p.drawRect(16, 10, 6, 4)
        elif self.icon_type == "delete":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(180, 60, 60))
            p.drawRect(6, 8, 12, 10)
            p.drawRect(8, 4, 8, 4)
            p.setBrush(QColor(230, 230, 230))
            p.drawRect(10, 10, 4, 6)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(6, 6, 18, 18)
            p.drawLine(18, 6, 6, 18)
        elif self.icon_type == "start_algo":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(60, 180, 80))
            poly_points = [QPoint(8, 6), QPoint(18, 12), QPoint(8, 18)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
        elif self.icon_type == "reset":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(60, 140, 220))
            p.drawRect(6, 6, 12, 12)
            p.setBrush(QColor(230, 230, 230))
            p.drawRect(9, 9, 6, 6)
            p.setBrush(QColor(60, 140, 220))
            poly_points = [QPoint(14, 8), QPoint(16, 8), QPoint(12, 4), 
                          QPoint(8, 8), QPoint(10, 8), QPoint(10, 16), 
                          QPoint(14, 16), QPoint(14, 8)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
        elif self.icon_type == "stop":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(200, 60, 60))
            p.drawRect(6, 6, 12, 12)
        elif self.icon_type == "continue":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(60, 180, 80))
            poly_points = [QPoint(8, 6), QPoint(18, 12), QPoint(8, 18)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
        elif self.icon_type == "algo":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(120, 120, 220))
            p.drawEllipse(4, 4, 6, 6)
            p.drawEllipse(14, 4, 6, 6)
            p.drawEllipse(9, 14, 6, 6)
        elif self.icon_type == "eye":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(120, 200, 180))
            p.drawEllipse(2, 8, 20, 10)
            p.setBrush(QColor(255, 255, 255))
            p.drawEllipse(8, 10, 4, 4)
        elif self.icon_type == "compare":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(100, 160, 220))
            p.drawRect(2, 8, 4, 10)
            p.drawRect(9, 4, 4, 14)
            p.drawRect(16, 0, 4, 18)
        elif self.icon_type == "split":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(150, 130, 220))
            p.drawRect(0, 0, 10, 10)
            p.drawRect(14, 0, 10, 10)
            p.drawRect(0, 14, 10, 10)
            p.drawRect(14, 14, 10, 10)
        elif self.icon_type == "ai":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(200, 180, 60))
            p.drawEllipse(4, 2, 16, 16)
            p.setBrush(QColor(60, 60, 60))
            p.drawRect(8, 16, 8, 4)
        elif self.icon_type == "ai_agent":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(60, 140, 220))
            p.drawEllipse(6, 2, 12, 12)
            p.setBrush(QColor(255, 255, 255))
            p.drawEllipse(8, 5, 3, 3)
            p.drawEllipse(13, 5, 3, 3)
            p.setBrush(QColor(100, 100, 100))
            p.drawRect(8, 11, 8, 2)
            p.setBrush(QColor(60, 140, 220))
            p.drawRect(12, 0, 2, 3)
            p.drawEllipse(11, 0, 4, 4)
            p.setPen(QPen(QColor(255, 255, 255), 1))
            p.drawArc(8, 4, 8, 6, 45 * 16, 90 * 16)
            p.drawArc(6, 8, 12, 4, 180 * 16, 180 * 16)
        elif self.icon_type == "analysis":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(220, 120, 80))
            p.drawEllipse(4, 4, 16, 16)
            p.setBrush(QColor(255, 255, 255))
            p.drawRect(10, 4, 2, 16)
        elif self.icon_type == "generate":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(100, 200, 140))
            p.drawRect(4, 6, 16, 12)
            p.setPen(QColor(255, 255, 255))
            p.drawRect(10, 3, 4, 6)
        elif self.icon_type == "save":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(140, 180, 220))
            p.drawRect(4, 6, 16, 12)
            p.setBrush(QColor(255, 255, 255))
            p.drawRect(8, 10, 8, 4)
        elif self.icon_type == "dataset":
            p.setPen(QPen(QColor(100, 160, 200), 2))
            p.setBrush(QColor(230, 240, 255))
            p.drawRect(2, 2, 20, 20)
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(100, 160, 200))
            p.drawRect(6, 6, 4, 4)
            p.drawRect(12, 6, 4, 4)
            p.drawRect(6, 12, 4, 4)
            p.drawRect(12, 12, 4, 4)
        elif self.icon_type == "dropdown":
            p.setPen(QPen(QColor(100, 160, 200), 2))
            p.setBrush(QColor(230, 240, 255))
            p.drawRect(2, 4, 20, 16)
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(100, 160, 200))
            poly_points = [QPoint(8, 13), QPoint(14, 13), QPoint(11, 17)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
        elif self.icon_type == "view":
            p.setPen(QPen(QColor(100, 160, 200), 2))
            p.setBrush(QColor(230, 240, 255))
            p.drawEllipse(4, 4, 16, 16)
            p.setBrush(QColor(100, 160, 200))
            p.drawEllipse(10, 8, 4, 4)
        elif self.icon_type == "add_node":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(60, 180, 80))
            p.drawEllipse(6, 6, 12, 12)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(12, 8, 12, 16)
            p.drawLine(8, 12, 16, 12)
        elif self.icon_type == "remove_node":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(220, 80, 60))
            p.drawEllipse(6, 6, 12, 12)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(8, 12, 16, 12)
        elif self.icon_type == "add_edge":
            p.setPen(QPen(QColor(100, 160, 200), 2))
            p.setBrush(Qt.transparent)
            p.drawEllipse(4, 4, 16, 16)
            p.drawLine(6, 12, 18, 12)
            p.drawLine(12, 6, 12, 18)
        elif self.icon_type == "beam_search":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(160, 120, 220))
            p.drawRect(4, 4, 4, 16)
            p.drawRect(10, 4, 4, 16)
            p.drawRect(16, 4, 4, 16)
            p.setBrush(QColor(255, 255, 255))
            p.drawRect(6, 10, 2, 4)
            p.drawRect(12, 8, 2, 6)
            p.drawRect(18, 12, 2, 2)
        elif self.icon_type == "hill_climbing":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(220, 160, 60))
            poly_points = [QPoint(12, 4), QPoint(4, 20), QPoint(20, 20)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
            p.setBrush(QColor(255, 255, 255))
            p.drawRect(10, 10, 4, 4)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(12, 6, 12, 10)
        elif self.icon_type == "puzzle":
            p.setPen(QPen(QColor(100, 100, 200), 2))
            p.setBrush(QColor(240, 240, 255))
            p.drawRect(4, 4, 16, 16)
            p.setPen(QPen(QColor(100, 100, 200), 1))
            p.drawLine(4, 10, 20, 10)
            p.drawLine(10, 4, 10, 20)
            p.setFont(QFont("Arial", 8, QFont.Bold))
            p.drawText(QRect(6, 6, 4, 4), Qt.AlignCenter, "1")
            p.drawText(QRect(14, 6, 4, 4), Qt.AlignCenter, "2")
            p.drawText(QRect(6, 14, 4, 4), Qt.AlignCenter, "3")
            p.drawText(QRect(14, 14, 4, 4), Qt.AlignCenter, "_")
        elif self.icon_type == "step_forward":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(60, 140, 220))
            poly_points = [QPoint(8, 6), QPoint(18, 12), QPoint(8, 18)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(6, 6, 6, 18)
        elif self.icon_type == "step_backward":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(140, 140, 220))
            poly_points = [QPoint(16, 6), QPoint(6, 12), QPoint(16, 18)]
            if len(poly_points) >= 3:
                p.drawPolygon(*poly_points)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(18, 6, 18, 18)
        elif self.icon_type == "randomize":
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(220, 140, 60))
            p.drawEllipse(4, 4, 16, 16)
            p.setPen(QPen(QColor(255, 255, 255), 2))
            p.drawLine(12, 7, 16, 11)
            p.drawLine(16, 11, 14, 16)
            p.drawLine(14, 16, 8, 14)
            p.drawLine(8, 14, 9, 9)
            p.drawLine(9, 9, 12, 7)
        elif self.icon_type == "settings":
            p.setPen(QPen(QColor(100, 100, 100), 2))
            p.setBrush(QColor(240, 240, 240))
            p.drawEllipse(4, 4, 16, 16)
            p.setBrush(QColor(100, 100, 100))
            p.drawEllipse(10, 6, 4, 4)
            p.setPen(QPen(QColor(100, 100, 100), 2))
            p.drawArc(6, 6, 12, 12, 45 * 16, 270 * 16)
        else:
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(150, 150, 150))
            p.drawEllipse(rect)
        p.end()
        self.setIcon(QIcon(pix))

class PuzzleCanvas(QWidget):
    start_goal_changed = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.size = 3
        self.tile_size = 100
        self.setMinimumSize(400, 450)
        
        self.start_state = [[1, 2, 3], [4, 5, 6], [7, 0, 8]]
        self.goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        self.current_state = copy.deepcopy(self.start_state)
        
        self.search_tree = None
        self.current_node = None
        self.solution_path = []
        self.current_step = 0
        self.animation_running = False
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.animation_step)
        self.animation_speed = 500  # ms
        
        self.colors = {
            'tile_bg': QColor(240, 248, 255),
            'tile_border': QColor(100, 149, 237),
            'empty_tile': QColor(200, 200, 200),
            'current_tile': QColor(173, 216, 230),
            'solution_tile': QColor(144, 238, 144),
            'frontier_tile': QColor(255, 255, 150),
            'explored_tile': QColor(220, 220, 220),
            'text': QColor(0, 0, 0)
        }
        
        self.dragging = False
        self.drag_start_pos = None
        self.drag_tile = None
        
        self.setMouseTracking(True)
    
    def reset_to_start(self):
        self.current_state = copy.deepcopy(self.start_state)
        self.current_step = 0
        self.solution_path = []
        self.current_node = None
        self.animation_timer.stop()
        self.update()
        self.start_goal_changed.emit()
    
    def set_goal_state(self, state):
        self.goal_state = copy.deepcopy(state)
        self.update()
        self.start_goal_changed.emit()
    
    def set_start_state(self, state):
        self.start_state = copy.deepcopy(state)
        self.current_state = copy.deepcopy(state)
        self.update()
        self.start_goal_changed.emit()
    
    def randomize(self):
        while True:
            numbers = list(range(9))
            random.shuffle(numbers)
            new_state = [[numbers[i*3 + j] for j in range(3)] for i in range(3)]
            
            if self.is_solvable(new_state):
                self.start_state = new_state
                self.current_state = copy.deepcopy(new_state)
                self.current_step = 0
                self.solution_path = []
                self.current_node = None
                self.update()
                self.start_goal_changed.emit()
                break
    
    def is_solvable(self, state):
        flat = [tile for row in state for tile in row]
        inversions = 0
        for i in range(len(flat)):
            for j in range(i + 1, len(flat)):
                if flat[i] != 0 and flat[j] != 0 and flat[i] > flat[j]:
                    inversions += 1
        return inversions % 2 == 0
    
    def get_blank_position(self, state):
        for i in range(3):
            for j in range(3):
                if state[i][j] == 0:
                    return (i, j)
        return None
    
    def get_possible_moves(self, state):
        moves = []
        blank_i, blank_j = self.get_blank_position(state)
        
        directions = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]
        
        for di, dj, action in directions:
            new_i, new_j = blank_i + di, blank_j + dj
            if 0 <= new_i < 3 and 0 <= new_j < 3:
                moves.append((new_i, new_j, action))
        
        return moves
    
    def apply_move(self, state, move_i, move_j):
        new_state = [row[:] for row in state]
        blank_i, blank_j = self.get_blank_position(state)
        
        new_state[blank_i][blank_j], new_state[move_i][move_j] = \
            new_state[move_i][move_j], new_state[blank_i][blank_j]
        
        return new_state
    
    def manhattan_distance(self, state):
        distance = 0
        for i in range(3):
            for j in range(3):
                tile = state[i][j]
                if tile != 0:
                    goal_i = (tile - 1) // 3
                    goal_j = (tile - 1) % 3
                    distance += abs(i - goal_i) + abs(j - goal_j)
        return distance
    
    def misplaced_tiles(self, state):
        count = 0
        for i in range(3):
            for j in range(3):
                if state[i][j] != 0 and state[i][j] != (i * 3 + j + 1):
                    count += 1
        return count
    
    def state_to_string(self, state):
        return str(state)
    
    def is_goal(self, state):
        return state == self.goal_state
    
    def solve_with_algorithm(self, algorithm, heuristic="manhattan", beam_width=3, depth_limit=10):
        self.reset_to_start()
        
        start_time = time.time()
        
        if algorithm == "BFS":
            solution = self.bfs_solve()
        elif algorithm == "DFS":
            solution = self.dfs_solve()
        elif algorithm == "UCS":
            solution = self.ucs_solve()
        elif algorithm == "DLS":
            solution = self.dls_solve(depth_limit)
        elif algorithm == "IDS":
            solution = self.ids_solve()
        elif algorithm == "A*":
            solution = self.a_star_solve(heuristic)
        elif algorithm == "Greedy":
            solution = self.greedy_solve(heuristic)
        elif algorithm == "Beam Search":
            solution = self.beam_search_solve(beam_width, heuristic)
        elif algorithm == "Hill Climbing":
            solution = self.hill_climbing_solve(heuristic)
        else:
            return None
        
        elapsed_time = time.time() - start_time
        
        if solution:
            self.solution_path = solution
            self.current_step = 0
            return {
                'solution': solution,
                'time': elapsed_time,
                'steps': len(solution) - 1
            }
        return None
    
    def bfs_solve(self):
        start_node = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'depth': 0
        }
        
        queue = deque([start_node])
        visited = set()
        visited.add(self.state_to_string(self.start_state))
        
        while queue:
            current = queue.popleft()
            
            if self.is_goal(current['state']):
                path = []
                while current:
                    path.insert(0, current['state'])
                    current = current['parent']
                return path
            
            for move_i, move_j, action in self.get_possible_moves(current['state']):
                new_state = self.apply_move(current['state'], move_i, move_j)
                state_str = self.state_to_string(new_state)
                
                if state_str not in visited:
                    visited.add(state_str)
                    new_node = {
                        'state': new_state,
                        'parent': current,
                        'action': action,
                        'depth': current['depth'] + 1
                    }
                    queue.append(new_node)
        
        return None
    
    def dfs_solve(self):
        start_node = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'depth': 0
        }
        
        stack = [start_node]
        visited = set()
        visited.add(self.state_to_string(self.start_state))
        
        while stack:
            current = stack.pop()
            
            if self.is_goal(current['state']):
                path = []
                while current:
                    path.insert(0, current['state'])
                    current = current['parent']
                return path
            
            moves = self.get_possible_moves(current['state'])
            for move_i, move_j, action in reversed(moves):
                new_state = self.apply_move(current['state'], move_i, move_j)
                state_str = self.state_to_string(new_state)
                
                if state_str not in visited:
                    visited.add(state_str)
                    new_node = {
                        'state': new_state,
                        'parent': current,
                        'action': action,
                        'depth': current['depth'] + 1
                    }
                    stack.append(new_node)
        
        return None
    
    def ucs_solve(self):
        start_node = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'cost': 0,
            'depth': 0
        }
        
        pq = [(0, 0, start_node)]
        visited = {}
        counter = 1
        
        while pq:
            cost, _, current = heapq.heappop(pq)
            state_str = self.state_to_string(current['state'])
            
            if state_str in visited and visited[state_str] <= cost:
                continue
            
            visited[state_str] = cost
            
            if self.is_goal(current['state']):
                path = []
                while current:
                    path.insert(0, current['state'])
                    current = current['parent']
                return path
            
            for move_i, move_j, action in self.get_possible_moves(current['state']):
                new_state = self.apply_move(current['state'], move_i, move_j)
                new_cost = cost + 1
                new_state_str = self.state_to_string(new_state)
                
                if new_state_str not in visited or new_cost < visited[new_state_str]:
                    new_node = {
                        'state': new_state,
                        'parent': current,
                        'action': action,
                        'cost': new_cost,
                        'depth': current['depth'] + 1
                    }
                    heapq.heappush(pq, (new_cost, counter, new_node))
                    counter += 1
        
        return None
    
    def dls_solve(self, limit):
        def dls_recursive(node, depth, visited):
            if depth > limit:
                return None
            
            if self.is_goal(node['state']):
                return node
            
            if depth == limit:
                return None
            
            state_str = self.state_to_string(node['state'])
            if state_str in visited:
                return None
            
            visited.add(state_str)
            
            for move_i, move_j, action in self.get_possible_moves(node['state']):
                new_state = self.apply_move(node['state'], move_i, move_j)
                new_node = {
                    'state': new_state,
                    'parent': node,
                    'action': action,
                    'depth': depth + 1
                }
                
                result = dls_recursive(new_node, depth + 1, visited)
                if result:
                    return result
            
            return None
        
        start_node = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'depth': 0
        }
        
        result = dls_recursive(start_node, 0, set())
        if result:
            path = []
            while result:
                path.insert(0, result['state'])
                result = result['parent']
            return path
        
        return None
    
    def ids_solve(self):
        depth = 0
        while True:
            solution = self.dls_solve(depth)
            if solution:
                return solution
            depth += 1
            if depth > 50:
                return None
    
    def a_star_solve(self, heuristic="manhattan"):
        def get_heuristic(state):
            if heuristic == "manhattan":
                return self.manhattan_distance(state)
            else:
                return self.misplaced_tiles(state)
        
        start_node = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'g': 0,
            'h': get_heuristic(self.start_state),
            'depth': 0
        }
        start_node['f'] = start_node['g'] + start_node['h']
        
        pq = [(start_node['f'], 0, start_node)]
        visited = {}
        counter = 1
        
        while pq:
            f, _, current = heapq.heappop(pq)
            state_str = self.state_to_string(current['state'])
            
            if state_str in visited and visited[state_str] <= current['g']:
                continue
            
            visited[state_str] = current['g']
            
            if self.is_goal(current['state']):
                path = []
                while current:
                    path.insert(0, current['state'])
                    current = current['parent']
                return path
            
            for move_i, move_j, action in self.get_possible_moves(current['state']):
                new_state = self.apply_move(current['state'], move_i, move_j)
                new_g = current['g'] + 1
                new_h = get_heuristic(new_state)
                new_f = new_g + new_h
                new_state_str = self.state_to_string(new_state)
                
                if new_state_str not in visited or new_g < visited[new_state_str]:
                    new_node = {
                        'state': new_state,
                        'parent': current,
                        'action': action,
                        'g': new_g,
                        'h': new_h,
                        'f': new_f,
                        'depth': current['depth'] + 1
                    }
                    heapq.heappush(pq, (new_f, counter, new_node))
                    counter += 1
        
        return None
    
    def greedy_solve(self, heuristic="manhattan"):
        def get_heuristic(state):
            if heuristic == "manhattan":
                return self.manhattan_distance(state)
            else:
                return self.misplaced_tiles(state)
        
        start_node = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'h': get_heuristic(self.start_state),
            'depth': 0
        }
        
        pq = [(start_node['h'], 0, start_node)]
        visited = set()
        counter = 1
        
        while pq:
            h, _, current = heapq.heappop(pq)
            state_str = self.state_to_string(current['state'])
            
            if state_str in visited:
                continue
            
            visited.add(state_str)
            
            if self.is_goal(current['state']):
                path = []
                while current:
                    path.insert(0, current['state'])
                    current = current['parent']
                return path
            
            for move_i, move_j, action in self.get_possible_moves(current['state']):
                new_state = self.apply_move(current['state'], move_i, move_j)
                new_state_str = self.state_to_string(new_state)
                
                if new_state_str not in visited:
                    new_node = {
                        'state': new_state,
                        'parent': current,
                        'action': action,
                        'h': get_heuristic(new_state),
                        'depth': current['depth'] + 1
                    }
                    heapq.heappush(pq, (new_node['h'], counter, new_node))
                    counter += 1
        
        return None
    
    def beam_search_solve(self, beam_width, heuristic="manhattan"):
        def get_heuristic(state):
            if heuristic == "manhattan":
                return self.manhattan_distance(state)
            else:
                return self.misplaced_tiles(state)
        
        current_level = [{
            'state': self.start_state,
            'parent': None,
            'action': None,
            'h': get_heuristic(self.start_state),
            'depth': 0
        }]
        
        visited = set()
        
        while current_level:
            next_level = []
            
            for node in current_level:
                state_str = self.state_to_string(node['state'])
                
                if state_str in visited:
                    continue
                
                visited.add(state_str)
                
                if self.is_goal(node['state']):
                    path = []
                    while node:
                        path.insert(0, node['state'])
                        node = node['parent']
                    return path
            
            all_children = []
            for node in current_level:
                for move_i, move_j, action in self.get_possible_moves(node['state']):
                    new_state = self.apply_move(node['state'], move_i, move_j)
                    new_state_str = self.state_to_string(new_state)
                    
                    if new_state_str not in visited:
                        child = {
                            'state': new_state,
                            'parent': node,
                            'action': action,
                            'h': get_heuristic(new_state),
                            'depth': node['depth'] + 1
                        }
                        all_children.append(child)
            
            all_children.sort(key=lambda x: x['h'])
            next_level = all_children[:beam_width]
            
            current_level = next_level
        
        return None
    
    def hill_climbing_solve(self, heuristic="manhattan"):
        def get_heuristic(state):
            if heuristic == "manhattan":
                return self.manhattan_distance(state)
            else:
                return self.misplaced_tiles(state)
        
        current = {
            'state': self.start_state,
            'parent': None,
            'action': None,
            'h': get_heuristic(self.start_state),
            'depth': 0
        }
        path = [current]
        
        visited = set()
        max_iterations = 1000
        
        for _ in range(max_iterations):
            if self.is_goal(current['state']):
                return [node['state'] for node in path]
            
            state_str = self.state_to_string(current['state'])
            if state_str in visited:
                break
            
            visited.add(state_str)
            
            neighbors = []
            for move_i, move_j, action in self.get_possible_moves(current['state']):
                new_state = self.apply_move(current['state'], move_i, move_j)
                new_state_str = self.state_to_string(new_state)
                
                if new_state_str not in visited:
                    neighbor = {
                        'state': new_state,
                        'parent': current,
                        'action': action,
                        'h': get_heuristic(new_state),
                        'depth': current['depth'] + 1
                    }
                    neighbors.append(neighbor)
            
            if not neighbors:
                break
            
            best_neighbor = min(neighbors, key=lambda x: x['h'])
            
            if best_neighbor['h'] <= current['h']:
                current = best_neighbor
                path.append(current)
            else:
                break
        
        return None
    
    def next_step(self):
        if self.solution_path and self.current_step < len(self.solution_path) - 1:
            self.current_step += 1
            self.current_state = [row[:] for row in self.solution_path[self.current_step]]
            self.update()
            return True
        return False
    
    def prev_step(self):
        if self.solution_path and self.current_step > 0:
            self.current_step -= 1
            self.current_state = [row[:] for row in self.solution_path[self.current_step]]
            self.update()
            return True
        return False
    
    def start_animation(self):
        if self.solution_path and self.current_step < len(self.solution_path) - 1:
            self.animation_timer.start(self.animation_speed)
            self.animation_running = True
    
    def pause_animation(self):
        self.animation_timer.stop()
        self.animation_running = False
    
    def animation_step(self):
        if self.solution_path and self.current_step < len(self.solution_path) - 1:
            self.next_step()
            if self.current_step >= len(self.solution_path) - 1:
                self.animation_timer.stop()
                self.animation_running = False
        else:
            self.animation_timer.stop()
            self.animation_running = False
    
    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        
        # Fill background
        p.fillRect(self.rect(), QColor(245, 245, 245))
        
        # Calculate center position
        total_width = 3 * self.tile_size
        total_height = 3 * self.tile_size
        x_offset = (self.width() - total_width) // 2
        y_offset = (self.height() - total_height) // 2 + 20  # Extra offset for better centering
        
        # Draw title
        p.setPen(QColor(0, 100, 200))
        p.setFont(QFont("Arial", 14, QFont.Bold))
        p.drawText(QRect(0, 10, self.width(), 30), Qt.AlignCenter, "8-Puzzle Solver")
        
        # Draw tiles
        for i in range(3):
            for j in range(3):
                x = x_offset + j * self.tile_size
                y = y_offset + i * self.tile_size
                tile_value = self.current_state[i][j]
                
                if tile_value == 0:
                    color = self.colors['empty_tile']
                elif self.solution_path and self.current_state == self.solution_path[self.current_step]:
                    color = self.colors['solution_tile']
                else:
                    color = self.colors['tile_bg']
                
                p.setBrush(color)
                p.setPen(QPen(self.colors['tile_border'], 2))
                p.drawRoundedRect(x, y, self.tile_size, self.tile_size, 10, 10)
                
                if tile_value != 0:
                    p.setPen(self.colors['text'])
                    p.setFont(QFont("Arial", 24, QFont.Bold))
                    p.drawText(QRect(x, y, self.tile_size, self.tile_size), 
                              Qt.AlignCenter, str(tile_value))
        
        # Draw step info at bottom
        p.setPen(QColor(100, 100, 100))
        p.setFont(QFont("Arial", 10))
        step_text = f"Step: {self.current_step}/{len(self.solution_path)-1 if self.solution_path else 0}"
        p.drawText(10, self.height() - 10, step_text)
        
        # Draw current state info
        manhattan = self.manhattan_distance(self.current_state)
        misplaced = self.misplaced_tiles(self.current_state)
        info_text = f"Manhattan: {manhattan} | Misplaced: {misplaced}"
        p.drawText(self.width() - 200, self.height() - 10, info_text)
        
        # Draw start/goal indicator
        if self.start_state != self.goal_state:
            p.setPen(QColor(0, 100, 200))
            p.setFont(QFont("Arial", 9, QFont.Bold))
            p.drawText(self.width() - 150, 15, "Start → Goal")
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            # Calculate center position
            total_width = 3 * self.tile_size
            total_height = 3 * self.tile_size
            x_offset = (self.width() - total_width) // 2
            y_offset = (self.height() - total_height) // 2 + 20
            
            x = event.x()
            y = event.y()
            
            for i in range(3):
                for j in range(3):
                    tile_x = x_offset + j * self.tile_size
                    tile_y = y_offset + i * self.tile_size
                    
                    if (tile_x <= x <= tile_x + self.tile_size and
                        tile_y <= y <= tile_y + self.tile_size):
                        
                        blank_i, blank_j = self.get_blank_position(self.current_state)
                        
                        if ((abs(i - blank_i) == 1 and j == blank_j) or
                            (abs(j - blank_j) == 1 and i == blank_i)):
                            
                            self.current_state[blank_i][blank_j], self.current_state[i][j] = \
                                self.current_state[i][j], self.current_state[blank_i][blank_j]
                            
                            self.update()
                            self.start_goal_changed.emit()
                            return
        
        super().mousePressEvent(event)
    
    def get_state(self):
        return self.current_state
    
    def set_state(self, state):
        self.current_state = [row[:] for row in state]
        self.update()

class TreeCanvas(QWidget):
    start_goal_changed = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(600, 500)
        
        self.tree_structure = None
        self.node_positions = {}
        self.selected_node = None
        self.hovered_node = None
        self.mode = "start"
        self.temp_edge_start = None
        self.temp_edge_end = None
        self.temp_edge_pos = None
        self.path_edges = []
        self.path_nodes = []
        self.node_costs = {}
        self.show_cost = False
        self.current_algorithm = None
        self.in_split_mode = False
        self.setMouseTracking(True)
        
        self.create_default_tree()
        
        self.node_colors = {
            'normal': QColor(100, 180, 255),
            'start': QColor(50, 205, 50),
            'goal': QColor(255, 105, 180),
            'selected': QColor(255, 215, 0),
            'hovered': QColor(173, 216, 230),
            'temp_edge': QColor(255, 100, 100),
            'path': QColor(255, 165, 0),
            'path_edge': QColor(255, 140, 0)
        }

    def create_default_tree(self):
        self.tree_structure = {
            'nodes': {
                'A': {'label': 'A', 'level': 0, 'is_start': True, 'is_goal': False, 'children': ['B', 'C']},
                'B': {'label': 'B', 'level': 1, 'is_start': False, 'is_goal': False, 'children': ['D', 'J', 'K']},
                'C': {'label': 'C', 'level': 1, 'is_start': False, 'is_goal': False, 'children': ['L', 'G', 'H']},
                'D': {'label': 'D', 'level': 2, 'is_start': False, 'is_goal': False, 'children': []},
                'J': {'label': 'J', 'level': 2, 'is_start': False, 'is_goal': False, 'children': []},
                'K': {'label': 'K', 'level': 2, 'is_start': False, 'is_goal': False, 'children': []},
                'L': {'label': 'L', 'level': 2, 'is_start': False, 'is_goal': False, 'children': []},
                'G': {'label': 'G', 'level': 3, 'is_start': False, 'is_goal': False, 'children': []},
                'H': {'label': 'H', 'level': 3, 'is_start': False, 'is_goal': True, 'children': []}
            },
            'edges': [
                ('A', 'B', 1), ('A', 'C', 1),
                ('B', 'D', 1), ('B', 'J', 1), ('B', 'K', 1),
                ('C', 'L', 1), ('C', 'G', 1), ('C', 'H', 1)
            ]
        }
        self.calculate_levels()
        self.calculate_node_positions()
        self.update()

    def calculate_levels(self):
        if not self.tree_structure:
            return
        
        for node in self.tree_structure['nodes'].values():
            node['level'] = -1
        
        start_node = None
        for label, node in self.tree_structure['nodes'].items():
            if node.get('is_start'):
                start_node = label
                break
        
        if not start_node:
            start_node = list(self.tree_structure['nodes'].keys())[0]
        
        children_map = {}
        for edge in self.tree_structure['edges']:
            if len(edge) == 3:
                parent, child, cost = edge
            else:
                parent, child = edge
                cost = 1
            
            if parent not in children_map:
                children_map[parent] = []
            children_map[parent].append((child, cost))
        
        parent_map = {}
        for edge in self.tree_structure['edges']:
            if len(edge) == 3:
                parent, child, cost = edge
            else:
                parent, child = edge
                cost = 1
            parent_map[child] = (parent, cost)
        
        queue = deque([(start_node, 0)])
        visited = set()
        
        while queue:
            current, level = queue.popleft()
            if current in visited:
                continue
                
            visited.add(current)
            self.tree_structure['nodes'][current]['level'] = level
            
            if current in children_map:
                for child, _ in children_map[current]:
                    if child not in visited:
                        queue.append((child, level + 1))
            
            if current in parent_map:
                parent, _ = parent_map[current]
                if parent not in visited:
                    queue.append((parent, level + 1))
        
        for label, node in self.tree_structure['nodes'].items():
            if node['level'] == -1:
                node['level'] = 0
        
        levels = {}
        for label, node in self.tree_structure['nodes'].items():
            level = node['level']
            if level not in levels:
                levels[level] = []
            levels[level].append(label)
        
        self.tree_structure['levels'] = dict(sorted(levels.items()))

    def calculate_node_positions(self):
        if not self.tree_structure or not self.tree_structure['nodes']:
            return
        
        width = self.width()
        height = self.height()
        
        margin_x = 80
        margin_y = 80
        
        draw_width = width - 2 * margin_x
        draw_height = height - 2 * margin_y
        
        if 'levels' not in self.tree_structure:
            self.calculate_levels()
            
        level_count = len(self.tree_structure['levels'])
        if level_count == 0:
            return
            
        level_height = draw_height / (level_count + 1)
        
        for level, nodes in self.tree_structure['levels'].items():
            y = margin_y + (level + 1) * level_height
            
            node_count = len(nodes)
            if node_count > 0:
                node_width = draw_width / (node_count + 1)
                
                for i, node in enumerate(nodes):
                    x = margin_x + (i + 1) * node_width
                    self.node_positions[node] = (x, y)

    def get_node_at_position(self, pos):
        for node, (x, y) in self.node_positions.items():
            distance = math.sqrt((pos.x() - x) ** 2 + (pos.y() - y) ** 2)
            if distance <= 20:
                return node
        return None

    def set_mode(self, mode):
        self.mode = mode
        self.temp_edge_start = None
        self.temp_edge_end = None
        self.temp_edge_pos = None
        self.update()

    def set_algorithm(self, algorithm):
        self.current_algorithm = algorithm
        cost_based_algorithms = ["UCS", "A*", "Greedy"]
        self.show_cost = (algorithm in cost_based_algorithms)
        self.update()

    def clear_marks(self):
        for node in self.tree_structure['nodes'].values():
            node['visited'] = False
            node['frontier'] = False
            node['path'] = False
        
        self.path_edges = []
        self.path_nodes = []
        
        self.update()

    def highlight_path(self, path):
        if not path or len(path) < 2:
            return
        
        self.clear_marks()
        
        self.path_nodes = path.copy()
        for node in path:
            if node in self.tree_structure['nodes']:
                self.tree_structure['nodes'][node]['path'] = True
        
        start_node = self.get_start_node()
        goal_node = self.get_goal_node()
        
        if start_node in self.tree_structure['nodes']:
            self.tree_structure['nodes'][start_node]['is_start'] = True
            self.tree_structure['nodes'][start_node]['path'] = True
        if goal_node in self.tree_structure['nodes']:
            self.tree_structure['nodes'][goal_node]['is_goal'] = True
            self.tree_structure['nodes'][goal_node]['path'] = True
        
        self.path_edges = []
        for i in range(len(path) - 1):
            node1 = path[i]
            node2 = path[i + 1]
            
            for edge in self.tree_structure['edges']:
                if len(edge) == 3:
                    parent, child, cost = edge
                else:
                    parent, child = edge
                    cost = 1
                    
                if (parent == node1 and child == node2) or (parent == node2 and child == node1):
                    self.path_edges.append((parent, child, cost))
                    break
        
        self.update()

    def reset_all(self):
        self.create_default_tree()
        self.path_edges = []
        self.path_nodes = []
        self.node_costs = {}
        self.show_cost = False
        self.current_algorithm = None
        self.start_goal_changed.emit()

    def add_node(self, label=None):
        if not label:
            letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            for char in letters:
                if char not in self.tree_structure['nodes']:
                    label = char
                    break
            
            if not label:
                base_label = f"N{len(self.tree_structure['nodes']) + 1}"
                label = base_label
                counter = 1
                while label in self.tree_structure['nodes']:
                    label = f"N{len(self.tree_structure['nodes']) + 1 + counter}"
                    counter += 1
        
        if label not in self.tree_structure['nodes']:
            self.tree_structure['nodes'][label] = {
                'label': label,
                'level': 0,
                'is_start': False,
                'is_goal': False,
                'children': []
            }
            
            width = self.width()
            height = self.height()
            self.node_positions[label] = (width // 2, height // 2)
            
            self.calculate_levels()
            self.update()
            self.start_goal_changed.emit()
            return label
        
        return None

    def remove_node(self, label):
        if label in self.tree_structure['nodes']:
            edges_to_remove = []
            for edge in self.tree_structure['edges']:
                if len(edge) == 3:
                    parent, child, _ = edge
                else:
                    parent, child = edge
                
                if label in (parent, child):
                    edges_to_remove.append(edge)
            
            for edge in edges_to_remove:
                self.tree_structure['edges'].remove(edge)
            
            del self.tree_structure['nodes'][label]
            
            if label in self.node_positions:
                del self.node_positions[label]
            
            if label in self.node_costs:
                del self.node_costs[label]
            
            for node in self.tree_structure['nodes'].values():
                if label in node['children']:
                    node['children'].remove(label)
            
            self.calculate_levels()
            self.update()
            self.start_goal_changed.emit()

    def add_edge(self, from_node, to_node, cost=1):
        if from_node == to_node:
            return False
            
        for edge in self.tree_structure['edges']:
            if len(edge) == 3:
                parent, child, _ = edge
            else:
                parent, child = edge
                
            if (parent == from_node and child == to_node) or (parent == to_node and child == from_node):
                return False
            
        if from_node not in self.tree_structure['nodes'] or to_node not in self.tree_structure['nodes']:
            return False
        
        self.tree_structure['edges'].append((from_node, to_node, cost))
        
        if to_node not in self.tree_structure['nodes'][from_node]['children']:
            self.tree_structure['nodes'][from_node]['children'].append(to_node)
        
        self.calculate_levels()
        self.update()
        return True

    def remove_edge(self, from_node, to_node):
        for edge in self.tree_structure['edges']:
            if len(edge) == 3:
                parent, child, cost = edge
            else:
                parent, child = edge
                cost = 1
                
            if (parent == from_node and child == to_node) or (parent == to_node and child == from_node):
                self.tree_structure['edges'].remove(edge)
                
                if to_node in self.tree_structure['nodes'][from_node]['children']:
                    self.tree_structure['nodes'][from_node]['children'].remove(to_node)
                
                self.calculate_levels()
                self.update()
                return True
        
        return False

    def update_node_cost(self, node, cost):
        self.node_costs[node] = cost
        self.update()

    def clear_costs(self):
        self.node_costs = {}
        self.update()

    def mousePressEvent(self, event):
        pos = event.pos()
        node = self.get_node_at_position(pos)
        
        if event.button() == Qt.LeftButton:
            if self.mode == "start":
                if node:
                    for n in self.tree_structure['nodes'].values():
                        n['is_start'] = False
                    
                    self.tree_structure['nodes'][node]['is_start'] = True
                    self.start_goal_changed.emit()
                    
            elif self.mode == "goal":
                if node:
                    for n in self.tree_structure['nodes'].values():
                        n['is_goal'] = False
                    
                    self.tree_structure['nodes'][node]['is_goal'] = True
                    self.start_goal_changed.emit()
                    
            elif self.mode == "add_node":
                if node:
                    new_node = self.add_node()
                    if new_node:
                        self.add_edge(node, new_node)
                else:
                    new_node = self.add_node()
                    if new_node:
                        self.node_positions[new_node] = (pos.x(), pos.y())
                        
            elif self.mode == "remove_node":
                if node:
                    self.remove_node(node)
                    
            elif self.mode == "add_edge":
                if node:
                    if self.temp_edge_start is None:
                        self.temp_edge_start = node
                        self.temp_edge_end = None
                        self.temp_edge_pos = pos
                        self.status_message = f"Selected first node: {node}. Now click second node."
                    else:
                        if self.temp_edge_start != node:
                            self.add_edge(self.temp_edge_start, node)
                            self.status_message = f"Edge added: {self.temp_edge_start} → {node}"
                        else:
                            self.status_message = "Cannot create edge from a node to itself"
                        
                        self.temp_edge_start = None
                        self.temp_edge_end = None
                        self.temp_edge_pos = None
        
        elif event.button() == Qt.RightButton:
            if self.mode == "add_edge":
                self.temp_edge_start = None
                self.temp_edge_end = None
                self.temp_edge_pos = None
                self.status_message = "Edge creation cancelled"
            else:
                self.selected_node = None
        
        self.update()

    def mouseMoveEvent(self, event):
        pos = event.pos()
        self.hovered_node = self.get_node_at_position(pos)
        
        if self.mode == "add_edge" and self.temp_edge_start:
            self.temp_edge_pos = pos
        
        if event.buttons() & Qt.LeftButton and self.selected_node:
            if self.selected_node in self.node_positions:
                self.node_positions[self.selected_node] = (pos.x(), pos.y())
        
        self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton and self.selected_node:
            self.selected_node = None
            self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        
        p.fillRect(self.rect(), Qt.white)
        
        if not self.tree_structure:
            p.setPen(QColor(100, 100, 100))
            p.setFont(QFont("Arial", 14))
            p.drawText(self.rect(), Qt.AlignCenter, "Tree Canvas - No tree structure")
            return
        
        # Draw edges
        for edge in self.tree_structure['edges']:
            if len(edge) == 3:
                parent, child, cost = edge
            else:
                parent, child = edge
                cost = 1
            
            if parent in self.node_positions and child in self.node_positions:
                is_path_edge = False
                for path_edge in self.path_edges:
                    if len(path_edge) == 3:
                        p_parent, p_child, p_cost = path_edge
                    else:
                        p_parent, p_child = path_edge
                        p_cost = 1
                    
                    if (p_parent == parent and p_child == child) or (p_parent == child and p_child == parent):
                        is_path_edge = True
                        break
                
                if not is_path_edge:
                    x1, y1 = self.node_positions[parent]
                    x2, y2 = self.node_positions[child]
                    
                    if self.show_cost:
                        p.setPen(QPen(QColor(150, 150, 150), 2))
                    else:
                        p.setPen(QPen(QColor(150, 150, 150), 2))
                    
                    p.drawLine(int(x1), int(y1), int(x2), int(y2))
                    
                    if self.show_cost:
                        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                        
                        p.setBrush(QColor(255, 255, 200))
                        p.setPen(QPen(QColor(100, 100, 100), 1))
                        p.drawEllipse(int(mx - 15), int(my - 15), 30, 30)
                        
                        p.setPen(QColor(0, 0, 0))
                        p.setFont(QFont("Arial", 9, QFont.Bold))
                        p.drawText(int(mx - 15), int(my - 15), 30, 30, Qt.AlignCenter, str(cost))
        
        # Draw path edges
        if self.path_edges:
            p.setPen(QPen(self.node_colors['path_edge'], 4))
            for edge in self.path_edges:
                if len(edge) == 3:
                    parent, child, cost = edge
                else:
                    parent, child = edge
                    cost = 1
                    
                if parent in self.node_positions and child in self.node_positions:
                    x1, y1 = self.node_positions[parent]
                    x2, y2 = self.node_positions[child]
                    p.drawLine(int(x1), int(y1), int(x2), int(y2))
                    
                    if self.show_cost:
                        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                        
                        p.setBrush(QColor(255, 255, 200))
                        p.setPen(QPen(QColor(100, 100, 100), 1))
                        p.drawEllipse(int(mx - 15), int(my - 15), 30, 30)
                        
                        p.setPen(QColor(0, 0, 0))
                        p.setFont(QFont("Arial", 9, QFont.Bold))
                        p.drawText(int(mx - 15), int(my - 15), 30, 30, Qt.AlignCenter, str(cost))
        
        # Draw temporary edge
        if self.temp_edge_start and self.temp_edge_start in self.node_positions and self.temp_edge_pos:
            x1, y1 = self.node_positions[self.temp_edge_start]
            x2, y2 = self.temp_edge_pos.x(), self.temp_edge_pos.y()
            
            p.setPen(QPen(self.node_colors['temp_edge'], 2, Qt.DashLine))
            p.drawLine(int(x1), int(y1), int(x2), int(y2))
            
            p.setBrush(self.node_colors['temp_edge'])
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(x2 - 5), int(y2 - 5), 10, 10)
            
            p.setPen(QColor(255, 100, 100))
            p.setFont(QFont("Arial", 10, QFont.Bold))
            p.drawText(int(x2 + 10), int(y2 - 10), "Click to connect")

        # Draw nodes
        for node, (x, y) in self.node_positions.items():
            if node not in self.tree_structure['nodes']:
                continue
                
            node_info = self.tree_structure['nodes'][node]
            
            if node_info.get('is_start'):
                color = self.node_colors['start']
            elif node_info.get('is_goal'):
                color = self.node_colors['goal']
            elif node == self.selected_node:
                color = self.node_colors['selected']
            elif node == self.hovered_node:
                color = self.node_colors['hovered']
            elif node in self.path_nodes:
                color = self.node_colors['path']
            else:
                color = self.node_colors['normal']
            
            p.setBrush(color)
            
            if node in self.path_nodes:
                p.setPen(QPen(QColor(50, 50, 50), 3))
            else:
                p.setPen(QPen(QColor(50, 50, 50), 2))
            
            p.drawEllipse(int(x - 20), int(y - 20), 40, 40)
            
            p.setPen(Qt.black)
            p.setFont(QFont("Arial", 12, QFont.Bold))
            p.drawText(int(x - 20), int(y - 20), 40, 40, Qt.AlignCenter, node)
            
            p.setPen(QColor(100, 100, 100))
            p.setFont(QFont("Arial", 9))
            level_text = f"L{node_info.get('level', 0)}"
            p.drawText(int(x - 20), int(y + 30), 40, 20, Qt.AlignCenter, level_text)
            
            if self.show_cost and node in self.node_costs:
                cost = self.node_costs[node]
                
                p.setBrush(QColor(255, 255, 200))
                p.setPen(QPen(QColor(100, 100, 100), 1))
                p.drawRect(int(x + 15), int(y - 35), 40, 20)
                
                p.setPen(QColor(0, 0, 0))
                p.setFont(QFont("Arial", 9, QFont.Bold))
                p.drawText(int(x + 15), int(y - 35), 40, 20, Qt.AlignCenter, f"C={cost}")
            
            if node_info.get('visited'):
                p.setPen(QPen(QColor(100, 180, 255), 3))
                p.drawEllipse(int(x - 15), int(y - 15), 30, 30)
            
            if node_info.get('frontier'):
                p.setPen(QPen(QColor(144, 238, 144), 3))
                p.drawEllipse(int(x - 18), int(y - 18), 36, 36)
        
        # Draw legend (hide when in split mode)
        if not self.in_split_mode:
            self.draw_legend(p)
        
        self.draw_current_mode(p)
        
        if self.path_nodes:
            self.draw_path_info(p)
        
        self.draw_algorithm_info(p)

    def draw_path_info(self, painter):
        if not self.path_nodes:
            return
            
        path_text = f"Optimal Path: {' → '.join(self.path_nodes)}"
        
        if self.show_cost and self.path_nodes:
            total_cost = 0
            for i in range(len(self.path_nodes) - 1):
                node1 = self.path_nodes[i]
                node2 = self.path_nodes[i + 1]
                
                for edge in self.tree_structure['edges']:
                    if len(edge) == 3:
                        parent, child, cost = edge
                    else:
                        parent, child = edge
                        cost = 1
                    
                    if (parent == node1 and child == node2) or (parent == node2 and child == node1):
                        total_cost += cost
                        break
            
            path_text += f" (Total Cost: {total_cost})"
        else:
            path_text += f" (Length: {len(self.path_nodes)-1} steps)"
        
        painter.setPen(QColor(255, 140, 0))
        painter.setFont(QFont("Arial", 11, QFont.Bold))
        painter.drawText(10, self.height() - 30, path_text)

    def draw_algorithm_info(self, painter):
        if self.current_algorithm:
            info_text = f"Algorithm: {self.current_algorithm}"
            
            if self.show_cost:
                info_text += " (Cost-based)"
            
            painter.setPen(QColor(0, 100, 200))
            painter.setFont(QFont("Arial", 10, QFont.Bold))
            painter.drawText(10, 15, info_text)
            
            if self.show_cost and self.node_costs:
                cost_nodes = len(self.node_costs)
                painter.setPen(QColor(100, 100, 100))
                painter.setFont(QFont("Arial", 9))
                painter.drawText(10, 35, f"Nodes with cost: {cost_nodes}")

    def draw_legend(self, painter):
        legend_x = self.width() - 200
        legend_y = 50
        
        painter.setBrush(QColor(240, 240, 240))
        painter.setPen(QColor(200, 200, 200))
        painter.drawRect(legend_x, legend_y, 180, 260)
        
        painter.setPen(Qt.black)
        painter.setFont(QFont("Arial", 10, QFont.Bold))
        painter.drawText(legend_x + 10, legend_y + 20, "Legend")
        
        items = [
            (self.node_colors['start'], "Start Node"),
            (self.node_colors['goal'], "Goal Node"),
            (self.node_colors['normal'], "Regular Node"),
            (self.node_colors['selected'], "Selected Node"),
            (self.node_colors['path'], "Path Node"),
            (self.node_colors['path_edge'], "Path Edge"),
            (QColor(150, 150, 150), "Regular Edge"),
            (self.node_colors['temp_edge'], "Temporary Edge"),
            (QColor(100, 100, 100), "Level (L0, L1, ...)")
        ]
        
        for i, (color, text) in enumerate(items):
            y = legend_y + 40 + i * 25
            
            painter.setBrush(color)
            painter.setPen(QPen(QColor(50, 50, 50), 1))
            
            if "Edge" in text:
                if "Path Edge" in text:
                    painter.setPen(QPen(color, 4))
                elif "Temporary Edge" in text:
                    pen = QPen(color, 2, Qt.DashLine)
                    painter.setPen(pen)
                else:
                    painter.setPen(QPen(color, 2))
                painter.drawLine(legend_x + 15, y + 6, legend_x + 27, y + 6)
                painter.setPen(QPen(QColor(50, 50, 50), 1))
            elif text == "Level (L0, L1, ...)":
                painter.setPen(QColor(100, 100, 100))
                painter.setFont(QFont("Arial", 9))
                painter.drawText(legend_x + 15, y + 10, "L0")
                painter.setPen(QPen(QColor(50, 50, 50), 1))
            else:
                painter.drawEllipse(legend_x + 15, y, 12, 12)
            
            painter.setPen(Qt.black)
            painter.setFont(QFont("Arial", 9))
            painter.drawText(legend_x + 35, y + 10, text)

    def draw_current_mode(self, painter):
        mode_text = ""
        
        if self.mode == "start":
            mode_text = "Start Mode: Click to set start node"
        elif self.mode == "goal":
            mode_text = "Goal Mode: Click to set goal node"
        elif self.mode == "add_node":
            mode_text = "Add Node Mode: Click to add new node"
        elif self.mode == "remove_node":
            mode_text = "Remove Node Mode: Click to remove node"
        elif self.mode == "add_edge":
            mode_text = "Add Edge Mode: Click first node, then second node"
            if self.temp_edge_start:
                mode_text += f" (Selected: {self.temp_edge_start})"
        
        painter.setPen(QColor(0, 100, 200))
        painter.setFont(QFont("Arial", 11, QFont.Bold))
        painter.drawText(10, 30, mode_text)
        
        if hasattr(self, 'status_message'):
            painter.setPen(QColor(200, 100, 100))
            painter.setFont(QFont("Arial", 10))
            painter.drawText(10, 50, self.status_message)
        
        if self.tree_structure:
            total_nodes = len(self.tree_structure['nodes'])
            total_edges = len(self.tree_structure['edges'])
            levels_count = len(self.tree_structure.get('levels', {}))
            
            stats_text = f"Nodes: {total_nodes} | Edges: {total_edges} | Levels: {levels_count}"
            
            if self.show_cost:
                stats_text += f" | Edge Costs: Yes"
            
            painter.setPen(QColor(100, 100, 100))
            painter.setFont(QFont("Arial", 10, QFont.Bold))
            painter.drawText(10, 70, stats_text)

    def resizeEvent(self, event):
        self.calculate_node_positions()
        super().resizeEvent(event)

    def get_start_node(self):
        for label, node in self.tree_structure['nodes'].items():
            if node.get('is_start'):
                return label
        return None

    def get_goal_node(self):
        for label, node in self.tree_structure['nodes'].items():
            if node.get('is_goal'):
                return label
        return None

    def get_neighbors(self, node):
        neighbors = []
        for edge in self.tree_structure['edges']:
            if len(edge) == 3:
                parent, child, cost = edge
            else:
                parent, child = edge
                cost = 1
                
            if parent == node:
                neighbors.append((child, cost))
            elif child == node:
                neighbors.append((parent, cost))
        return neighbors

    def load_tree_from_file(self, filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if data.get('type') == 'tree':
                if 'nodes' in data:
                    self.tree_structure['nodes'] = data['nodes']
                
                if 'edges' in data:
                    self.tree_structure['edges'] = []
                    for edge in data['edges']:
                        if len(edge) == 3:
                            self.tree_structure['edges'].append(tuple(edge))
                        elif len(edge) == 2:
                            self.tree_structure['edges'].append((edge[0], edge[1], 1))
                
                if 'node_positions' in data:
                    self.node_positions = {}
                    for node, pos in data['node_positions'].items():
                        self.node_positions[node] = tuple(pos)
                
                self.calculate_levels()
                if not self.node_positions:
                    self.calculate_node_positions()
                
                self.update()
                self.start_goal_changed.emit()
                return True, "Tree loaded successfully"
            
            elif data.get('format') == 'tree_text':
                self.tree_structure = {
                    'nodes': {},
                    'edges': []
                }
                self.node_positions = {}
                
                if 'nodes' in data:
                    for node_id, node_data in data['nodes'].items():
                        self.tree_structure['nodes'][node_id] = {
                            'label': node_data.get('label', node_id),
                            'level': node_data.get('level', 0),
                            'is_start': node_data.get('is_start', False),
                            'is_goal': node_data.get('is_goal', False),
                            'children': node_data.get('children', [])
                        }
                
                if 'edges' in data:
                    self.tree_structure['edges'] = []
                    for edge in data['edges']:
                        if len(edge) == 3:
                            self.tree_structure['edges'].append(tuple(edge))
                        elif len(edge) == 2:
                            self.tree_structure['edges'].append((edge[0], edge[1], 1))
                
                self.calculate_levels()
                self.calculate_node_positions()
                
                self.update()
                self.start_goal_changed.emit()
                return True, "Tree loaded successfully"
            
            elif 'tree' in data:
                self.tree_structure = {
                    'nodes': {},
                    'edges': []
                }
                self.node_positions = {}
                
                tree_data = data['tree']
                for node_id, node_info in tree_data.items():
                    self.tree_structure['nodes'][node_id] = {
                        'label': node_info.get('label', node_id),
                        'level': node_info.get('level', 0),
                        'is_start': node_info.get('is_start', False),
                        'is_goal': node_info.get('is_goal', False),
                        'children': node_info.get('children', [])
                    }
                
                for parent_id, parent_info in self.tree_structure['nodes'].items():
                    for child_id in parent_info['children']:
                        if child_id in self.tree_structure['nodes']:
                            self.tree_structure['edges'].append((parent_id, child_id, 1))
                
                self.calculate_levels()
                self.calculate_node_positions()
                
                self.update()
                self.start_goal_changed.emit()
                return True, "Tree loaded successfully"
            
            else:
                return False, "Invalid tree file format"
                
        except json.JSONDecodeError as e:
            return False, f"JSON parsing error: {str(e)}"
        except Exception as e:
            return False, f"Error loading tree file: {str(e)}"

    def save_tree_to_file(self, filepath):
        try:
            data = {
                'type': 'tree',
                'nodes': self.tree_structure['nodes'],
                'edges': self.tree_structure['edges'],
                'node_positions': {k: list(v) for k, v in self.node_positions.items()}
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            return True, "Tree saved successfully"
        except Exception as e:
            return False, f"Error saving tree: {str(e)}"

class Canvas(QWidget):
    start_goal_changed = pyqtSignal()

    def __init__(self, rows=30, cols=30, cell=20, view_mode="Maze", parent=None):
        super().__init__(parent)
        self.rows = rows
        self.cols = cols
        self.cell = cell
        
        self.grid_width = self.cols * self.cell
        self.grid_height = self.rows * self.cell
        
        self.setFixedSize(self.grid_width + 40, self.grid_height + 40)
        
        self.view_mode = view_mode
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.mode = "wall"
        self.dragging = False
        self.drag_src = None
        self.setMouseTracking(True)
        self.initialize_empty_grid()
        
        self.recalculate_offsets()
        
        self.resize_timer = QTimer()
        self.resize_timer.setSingleShot(True)
        self.resize_timer.timeout.connect(self.recalculate_offsets)

    def recalculate_offsets(self):
        self.x_offset = (self.width() - self.grid_width) // 2
        self.y_offset = (self.height() - self.grid_height) // 2
        self.update()

    def initialize_empty_grid(self):
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.update()

    def set_view_mode(self, mode):
        self.view_mode = mode
        self.update()

    def set_mode(self, m):
        self.mode = m

    def clear_marks(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] in (2, 3, 4):
                    self.grid[r][c] = 0
        self.update()

    def reset_all(self):
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.update()
        self.start_goal_changed.emit()

    def delete_all(self):
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = None
        self.goal = None
        self.update()
        self.start_goal_changed.emit()

    def generate_maze(self, density=0.3):
        for r in range(self.rows):
            for c in range(self.cols):
                self.grid[r][c] = 1 if random.random() < density else 0
        if self.start:
            sr, sc = self.start
            self.grid[sr][sc] = 5
        if self.goal:
            gr, gc = self.goal
            self.grid[gr][gc] = 6
        self.update()
        self.start_goal_changed.emit()

    def load_problem_from_file(self, filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            
            try:
                data = json.loads(content)
                if isinstance(data, dict) and 'cells' in data:
                    cells = data['cells']
                    start = data.get('start')
                    goal = data.get('goal')
                    
                    if len(cells) <= self.rows and len(cells[0]) <= self.cols:
                        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
                        
                        for r in range(min(len(cells), self.rows)):
                            for c in range(min(len(cells[0]), self.cols)):
                                self.grid[r][c] = cells[r][c]
                        
                        self.start = None
                        self.goal = None
                        
                        if start:
                            sr, sc = start
                            if 0 <= sr < self.rows and 0 <= sc < self.cols:
                                self.start = (sr, sc)
                                self.grid[sr][sc] = 5
                        
                        if goal:
                            gr, gc = goal
                            if 0 <= gr < self.rows and 0 <= gc < self.cols:
                                self.goal = (gr, gc)
                                self.grid[gr][gc] = 6
                        
                        self.update()
                        self.start_goal_changed.emit()
                        return True
            except json.JSONDecodeError:
                pass
            
            lines = content.split('\n')
            if len(lines) > 0:
                self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
                
                self.start = None
                self.goal = None
                
                start_found = False
                goal_found = False
                
                for r, line in enumerate(lines):
                    if r >= self.rows:
                        break
                    for c, char in enumerate(line):
                        if c >= self.cols:
                            break
                        
                        if char == 'S' or char == 's':
                            self.start = (r, c)
                            self.grid[r][c] = 5
                            start_found = True
                        elif char == 'G' or char == 'g':
                            self.goal = (r, c)
                            self.grid[r][c] = 6
                            goal_found = True
                        elif char == '#' or char == '1' or char == 'X' or char == 'x':
                            self.grid[r][c] = 1
                        elif char == '.' or char == '0' or char == ' ':
                            self.grid[r][c] = 0
                
                if not start_found and self.start:
                    sr, sc = self.start
                    self.grid[sr][sc] = 5
                
                if not goal_found and self.goal:
                    gr, gc = self.goal
                    self.grid[gr][gc] = 6
                
                self.update()
                self.start_goal_changed.emit()
                return True
            
            return False
            
        except Exception as e:
            print(f"Error loading problem file: {e}")
            return False

    def cell_at(self, x, y):
        adjusted_x = x - self.x_offset
        adjusted_y = y - self.y_offset
        
        if adjusted_x < 0 or adjusted_y < 0:
            return None
            
        c = adjusted_x // self.cell
        r = adjusted_y // self.cell
        if 0 <= r < self.rows and 0 <= c < self.cols:
            return (r, c)
        return None

    def mousePressEvent(self, event):
        pos = self.cell_at(event.x(), event.y())
        if not pos:
            return
        r, c = pos

        if self.mode == "start":
            if self.start:
                sr, sc = self.start
                if (sr, sc) != self.goal:
                    self.grid[sr][sc] = 0
            self.start = (r, c)
            self.grid[r][c] = 5
            self.start_goal_changed.emit()

        elif self.mode == "goal":
            if self.goal:
                gr, gc = self.goal
                if (gr, gc) != self.start:
                    self.grid[gr][gc] = 0
            self.goal = (r, c)
            self.grid[r][c] = 6
            self.start_goal_changed.emit()

        elif self.mode == "wall" or self.mode == "add":
            if (r, c) != self.start and (r, c) != self.goal:
                if self.mode == "wall":
                    self.grid[r][c] = 1
                else:
                    self.grid[r][c] = 0 if self.grid[r][c] == 1 else 1

        elif self.mode == "delete":
            if (r, c) != self.start and (r, c) != self.goal:
                self.grid[r][c] = 0

        elif self.mode == "drag":
            self.dragging = True
            self.drag_src = (r, c)

        self.update()

    def mouseMoveEvent(self, event):
        pos = self.cell_at(event.x(), event.y())
        if not pos:
            return
        r, c = pos

        if event.buttons() & Qt.LeftButton:
            if self.mode == "wall":
                if (r, c) != self.start and (r, c) != self.goal:
                    self.grid[r][c] = 1
                    self.update()

            elif self.mode == "add":
                if (r, c) != self.start and (r, c) != self.goal:
                    if self.grid[r][c] == 1:
                        self.grid[r][c] = 0
                    elif self.grid[r][c] == 0:
                        self.grid[r][c] = 1
                    self.update()

            elif self.mode == "delete":
                if (r, c) != self.start and (r, c) != self.goal:
                    self.grid[r][c] = 0
                    self.update()

            elif self.mode == "drag" and self.dragging and self.drag_src:
                sr, sc = self.drag_src
                if (r, c) != self.start and (r, c) != self.goal and (sr, sc) != self.start and (sr, sc) != self.goal:
                    temp = self.grid[sr][sc]
                    self.grid[sr][sc] = self.grid[r][c]
                    self.grid[r][c] = temp
                    self.drag_src = (r, c)
                    self.update()

    def mouseReleaseEvent(self, event):
        if self.mode == "drag":
            self.dragging = False
            self.drag_src = None

    def paintEvent(self, event):
        p = QPainter(self)

        if self.view_mode == "Tree":
            p.fillRect(self.rect(), QColor(240, 248, 255))
        else:
            p.fillRect(self.rect(), QColor(255, 255, 255))

        for r in range(self.rows):
            for c in range(self.cols):
                rect = QRect(c * self.cell + self.x_offset, 
                            r * self.cell + self.y_offset, 
                            self.cell, self.cell)
                v = self.grid[r][c]

                if self.view_mode == "Tree":
                    if v == 0:
                        p.fillRect(rect, QColor(240, 255, 240))
                    elif v == 1:
                        p.fillRect(rect, QColor(139, 69, 19))
                    elif v == 2:
                        p.fillRect(rect, QColor(173, 216, 230))
                    elif v == 3:
                        p.fillRect(rect, QColor(144, 238, 144))
                    elif v == 4:
                        p.fillRect(rect, QColor(255, 215, 0))
                    elif v == 5:
                        p.fillRect(rect, QColor(50, 205, 50))
                    elif v == 6:
                        p.fillRect(rect, QColor(255, 105, 180))

                else:
                    if v == 0:
                        p.fillRect(rect, QColor(255, 255, 255))
                    elif v == 1:
                        p.fillRect(rect, QColor(50, 50, 50))
                    elif v == 2:
                        p.fillRect(rect, QColor(100, 180, 255))
                    elif v == 3:
                        p.fillRect(rect, QColor(120, 255, 120))
                    elif v == 4:
                        p.fillRect(rect, QColor(255, 220, 100))
                    elif v == 5:
                        p.fillRect(rect, QColor(0, 255, 0))
                    elif v == 6:
                        p.fillRect(rect, QColor(255, 0, 255))

                if v == 5 or v == 6:
                    p.setFont(QFont("Arial", 14, QFont.Bold))
                    text_rect = QRect(rect)
                    if v == 5:
                        p.setPen(QColor(0, 100, 0))
                        p.drawText(text_rect, Qt.AlignCenter, "S")
                    else:
                        p.setPen(QColor(139, 0, 139))
                        p.drawText(text_rect, Qt.AlignCenter, "G")
                
                if self.view_mode == "Tree":
                    p.setPen(QColor(210, 180, 140))
                else:
                    p.setPen(QColor(200, 200, 200))

                p.drawRect(rect)

        p.setPen(QColor(100, 100, 100))
        p.setFont(QFont("Arial", 10))
        p.drawText(10, 20, self.view_mode)

    def resizeEvent(self, event):
        self.resize_timer.start(100)
        super().resizeEvent(event)

class PuzzleSolverDialog(QDialog):
    def __init__(self, puzzle_canvas, parent=None):
        super().__init__(parent)
        self.puzzle_canvas = puzzle_canvas
        self.setWindowTitle("🧩 8-Puzzle Solver")
        self.setFixedSize(600, 500)
        
        layout = QVBoxLayout(self)
        
        title = QLabel("🧩 8-Puzzle Solver")
        title.setStyleSheet("""
            QLabel {
                color: #0066cc;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
                background-color: #f0f8ff;
                border: 1px solid #cce0ff;
                border-radius: 6px;
                text-align: center;
            }
        """)
        layout.addWidget(title)
        
        settings_group = QGroupBox("Algorithm Settings")
        settings_layout = QGridLayout(settings_group)
        
        settings_layout.addWidget(QLabel("Algorithm:"), 0, 0)
        self.algorithm_combo = QComboBox()
        self.algorithm_combo.addItems(["BFS", "DFS", "UCS", "DLS", "IDS", "A*", "Greedy", "Beam Search", "Hill Climbing"])
        settings_layout.addWidget(self.algorithm_combo, 0, 1)
        
        settings_layout.addWidget(QLabel("Heuristic:"), 1, 0)
        self.heuristic_combo = QComboBox()
        self.heuristic_combo.addItems(["Manhattan", "Misplaced Tiles"])
        settings_layout.addWidget(self.heuristic_combo, 1, 1)
        
        settings_layout.addWidget(QLabel("Beam Width:"), 2, 0)
        self.beam_spin = QSpinBox()
        self.beam_spin.setRange(1, 10)
        self.beam_spin.setValue(3)
        settings_layout.addWidget(self.beam_spin, 2, 1)
        
        settings_layout.addWidget(QLabel("Depth Limit:"), 3, 0)
        self.depth_spin = QSpinBox()
        self.depth_spin.setRange(1, 100)
        self.depth_spin.setValue(10)
        settings_layout.addWidget(self.depth_spin, 3, 1)
        
        layout.addWidget(settings_group)
        
        solution_group = QGroupBox("Solution Info")
        solution_layout = QVBoxLayout(solution_group)
        
        self.solution_info = QLabel("No solution yet")
        self.solution_info.setStyleSheet("""
            QLabel {
                padding: 8px;
                background-color: #f9f9f9;
                border: 1px solid #e0e0e0;
                border-radius: 4px;
                font-size: 11px;
            }
        """)
        self.solution_info.setWordWrap(True)
        solution_layout.addWidget(self.solution_info)
        
        layout.addWidget(solution_group)
        
        button_layout = QHBoxLayout()
        
        self.solve_btn = QPushButton("Solve")
        self.solve_btn.setIcon(QIcon.fromTheme("system-run"))
        self.solve_btn.clicked.connect(self.solve_puzzle)
        
        self.step_btn = QPushButton("Step")
        self.step_btn.setIcon(QIcon.fromTheme("go-next"))
        self.step_btn.clicked.connect(self.step_solution)
        
        self.auto_btn = QPushButton("Auto Play")
        self.auto_btn.setIcon(QIcon.fromTheme("media-playback-start"))
        self.auto_btn.clicked.connect(self.auto_play)
        
        button_layout.addWidget(self.solve_btn)
        button_layout.addWidget(self.step_btn)
        button_layout.addWidget(self.auto_btn)
        
        layout.addLayout(button_layout)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Close)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)
        
        self.solution_ready = False
    
    def solve_puzzle(self):
        algorithm = self.algorithm_combo.currentText()
        heuristic_text = self.heuristic_combo.currentText()
        if "Manhattan" in heuristic_text:
            heuristic = "manhattan"
        else:
            heuristic = "misplaced"
            
        beam_width = self.beam_spin.value()
        depth_limit = self.depth_spin.value()
        
        self.solution_info.setText(f"Solving with {algorithm}... Please wait...")
        QApplication.processEvents()
        
        result = self.puzzle_canvas.solve_with_algorithm(
            algorithm, heuristic, beam_width, depth_limit
        )
        
        if result:
            solution_info = f"""
            ✅ Solution Found!
            • Algorithm: {algorithm}
            • Time: {result['time']:.4f} seconds
            • Steps: {result['steps']}
            • Path Length: {len(result['solution'])} states
            """
            
            self.solution_info.setText(solution_info)
            
            self.step_btn.setEnabled(True)
            self.auto_btn.setEnabled(True)
            self.solution_ready = True
            
            self.puzzle_canvas.current_step = 0
            self.puzzle_canvas.current_state = [row[:] for row in result['solution'][0]]
            self.puzzle_canvas.update()
            
        else:
            self.solution_info.setText("❌ No solution found!")
            self.step_btn.setEnabled(False)
            self.auto_btn.setEnabled(False)
            self.solution_ready = False

    def step_solution(self):
        if self.solution_ready and self.puzzle_canvas.next_step():
            current_state = self.puzzle_canvas.get_state()
            step_info = f"""
            Step {self.puzzle_canvas.current_step}:
            {current_state[0]}
            {current_state[1]}
            {current_state[2]}
            """
            self.solution_info.setText(step_info)
        elif self.puzzle_canvas.current_step >= len(self.puzzle_canvas.solution_path) - 1:
            self.solution_info.setText("✅ Solution complete!")
            self.step_btn.setEnabled(False)
            self.auto_btn.setEnabled(False)

    def auto_play(self):
        if not self.solution_ready:
            return
            
        self.puzzle_canvas.start_animation()
        self.solution_info.setText("▶ Auto-playing solution...")

class DatasetGenerator:
    @staticmethod
    def generate_all_datasets():
        datasets = {
            "puzzle": DatasetGenerator.get_standard_puzzle(),
            "tree": DatasetGenerator.get_tree_structure(),
            "maze": DatasetGenerator.get_perfect_maze_30x30(),
            "minimal_puzzle": DatasetGenerator.get_minimal_puzzle(),
            "minimal_maze": DatasetGenerator.get_minimal_maze(),
            "grid": DatasetGenerator.get_standard_grid()
        }
        
        return datasets
    
    @staticmethod
    def get_standard_puzzle():
        return {
            "name": "Standard 8-Puzzle",
            "type": "puzzle",
            "size": "3x3",
            "goal_state": [[1, 2, 3], [4, 5, 6], [7, 8, 0]],
            "start_state": [[1, 2, 3], [4, 0, 6], [7, 5, 8]],
            "analysis": {
                "solvable": True,
                "optimal_steps": 2,
                "solution": ["Move 5 right", "Move 8 left"]
            }
        }
    
    @staticmethod
    def get_minimal_puzzle():
        return {
            "name": "Minimal 8-Puzzle",
            "type": "puzzle",
            "size": "3x3",
            "goal_state": [[1, 2, 3], [4, 5, 6], [7, 8, 0]],
            "start_state": [[1, 2, 3], [4, 5, 6], [7, 0, 8]],
            "analysis": {
                "solvable": True,
                "optimal_steps": 1,
                "solution": ["Move 8 left"]
            }
        }
    
    @staticmethod
    def get_tree_structure():
        return {
            "name": "Tree Structure from Image",
            "type": "tree",
            "nodes": {
                'A': {"label": "A", "level": 0, "is_start": True, "is_goal": False, "children": ["B", "C"]},
                'B': {"label": "B", "level": 1, "is_start": False, "is_goal": False, "children": ["D", "J", "K"]},
                'C': {"label": "C", "level": 1, "is_start": False, "is_goal": False, "children": ["L", "G", "H"]},
                'D': {"label": "D", "level": 2, "is_start": False, "is_goal": False, "children": []},
                'J': {"label": "J", "level": 2, "is_start": False, "is_goal": False, "children": []},
                'K': {"label": "K", "level": 2, "is_start": False, "is_goal": False, "children": []},
                'L': {"label": "L", "level": 2, "is_start": False, "is_goal": False, "children": []},
                'G': {"label": "G", "level": 3, "is_start": False, "is_goal": False, "children": []},
                'H': {"label": "H", "level": 3, "is_start": False, "is_goal": True, "children": []}
            },
            "edges": [
                ("A", "B", 1), ("A", "C", 1),
                ("B", "D", 1), ("B", "J", 1), ("B", "K", 1),
                ("C", "L", 1), ("C", "G", 1), ("C", "H", 1)
            ],
            "levels": {
                0: ["A"],
                1: ["B", "C"],
                2: ["D", "J", "K", "L"],
                3: ["G", "H"]
            },
            "optimal_path": {
                "nodes": ["A", "C", "H"],
                "total_cost": 2
            }
        }
    
    @staticmethod
    def generate_perfect_maze(rows=30, cols=30):
        maze = [[1 for _ in range(cols)] for _ in range(rows)]
        
        start_r, start_c = 0, 0
        maze[start_r][start_c] = 0
        walls = []
        if start_r > 1: walls.append((start_r-1, start_c))
        if start_r < rows-2: walls.append((start_r+1, start_c))
        if start_c > 1: walls.append((start_r, start_c-1))
        if start_c < cols-2: walls.append((start_r, start_c+1))
        
        while walls:
            r, c = random.choice(walls)
            walls.remove((r, c))
            
            visited_neighbors = 0
            if r > 0 and maze[r-1][c] == 0: visited_neighbors += 1
            if r < rows-1 and maze[r+1][c] == 0: visited_neighbors += 1
            if c > 0 and maze[r][c-1] == 0: visited_neighbors += 1
            if c < cols-1 and maze[r][c+1] == 0: visited_neighbors += 1
            
            if visited_neighbors == 1:
                maze[r][c] = 0
                
                if r > 0 and maze[r-1][c] == 1 and (r-1, c) not in walls:
                    walls.append((r-1, c))
                if r < rows-1 and maze[r+1][c] == 1 and (r+1, c) not in walls:
                    walls.append((r+1, c))
                if c > 0 and maze[r][c-1] == 1 and (r, c-1) not in walls:
                    walls.append((r, c-1))
                if c < cols-1 and maze[r][c+1] == 1 and (r, c+1) not in walls:
                    walls.append((r, c+1))
        
        maze[rows-1][cols-1] = 0
        if maze[rows-2][cols-1] == 1 and maze[rows-1][cols-2] == 1:
            maze[rows-2][cols-1] = 0
        
        return maze
    
    @staticmethod
    def get_perfect_maze_30x30():
        maze = DatasetGenerator.generate_perfect_maze(30, 30)
        
        return {
            "name": "Perfect Maze 30x30",
            "type": "maze",
            "size": "30x30",
            "start": [0, 0],
            "goal": [29, 29],
            "maze_matrix": maze
        }
    
    @staticmethod
    def get_minimal_maze():
        return {
            "name": "Minimal Solvable Maze",
            "type": "maze",
            "size": "3x3",
            "maze_matrix": [
                [0, 0, 0],
                [1, 1, 0],
                [1, 1, 0]
            ],
            "start": [0, 0],
            "goal": [2, 2]
        }
    
    @staticmethod
    def generate_grid(rows=30, cols=30, obstacle_density=0.2):
        grid = [[0 for _ in range(cols)] for _ in range(rows)]
        
        for r in range(rows):
            for c in range(cols):
                if random.random() < obstacle_density:
                    grid[r][c] = 1
        
        for i in range(0, rows, 5):
            for j in range(0, cols, 3):
                if i < rows and j < cols:
                    grid[i][j] = 1
        
        for i in range(rows//4, rows//4 + 5):
            for j in range(cols//4, cols//4 + 5):
                if i < rows and j < cols:
                    grid[i][j] = 0
        
        return grid
    
    @staticmethod
    def get_standard_grid():
        grid = DatasetGenerator.generate_grid(30, 30, 0.25)
        
        return {
            "name": "Standard Grid 30x30",
            "type": "grid",
            "size": "30x30",
            "grid_matrix": grid,
            "suggested_starts": [[0, 0], [15, 15], [0, 15]],
            "suggested_goals": [[29, 29], [29, 0], [0, 29]]
        }

class DropdownButton(QPushButton):
    selection_changed = pyqtSignal(str)

    def __init__(self, text="Select", parent=None):
        super().__init__(text, parent)
        self.current_text = text
        self.setMinimumHeight(30)
        self.setStyleSheet("""
            QPushButton {
                text-align: left;
                padding-left: 8px;
                background-color: #e6f2ff;
                border: 1px solid #99ccff;
                border-radius: 4px;
                font-weight: bold;
                min-width: 120px;
            }
            QPushButton:hover {
                background-color: #d6e8ff;
            }
            QPushButton:pressed {
                background-color: #c6dfff;
            }
        """)

        self.menu = QMenu(self)
        self.menu.setStyleSheet("""
            QMenu {
                background-color: white;
                border: 1px solid #cccccc;
                padding: 2px;
            }
            QMenu::item {
                padding: 4px 20px;
            }
            QMenu::item:selected {
                background-color: #e6f2ff;
                color: #0066cc;
            }
        """)

        self.clicked.connect(self.show_menu)

    def add_items(self, items):
        self.items = items
        for item in items:
            action = QAction(item, self)
            action.triggered.connect(lambda checked, i=item: self.on_item_selected(i))
            self.menu.addAction(action)

    def show_menu(self):
        self.menu.exec_(self.mapToGlobal(QPoint(0, self.height())))

    def on_item_selected(self, item):
        self.current_text = item
        self.setText(item)
        self.selection_changed.emit(item)

    def currentText(self):
        return self.current_text

class AlgoSelectDialog(QDialog):
    def __init__(self, parent=None, selected=None):
        super().__init__(parent)
        self.setWindowTitle("Select Algorithms to show")
        self.setModal(True)
        self.setFixedSize(300, 300)

        layout = QVBoxLayout(self)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        self.checks = {}
        algorithms = ["BFS", "DFS", "UCS", "Greedy", "A*", "DLS", "IDS", "Hill Climbing", "Beam Search"]
        for name in algorithms:
            cb = QCheckBox(name)
            if selected and name in selected:
                cb.setChecked(True)
            container_layout.addWidget(cb)
            self.checks[name] = cb

        container_layout.addStretch()
        scroll.setWidget(container)
        layout.addWidget(scroll)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

    def selected(self):
        return [n for n, cb in self.checks.items() if cb.isChecked()]

class CompareDialog(QDialog):
    def __init__(self, results, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Compare Results")
        self.setFixedSize(500, 300)

        layout = QVBoxLayout(self)

        table = QTableWidget(self)
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["Algorithm", "Time (s)", "Visited", "PathLen/Cost"])
        table.setRowCount(len(results))

        for i, row in enumerate(results):
            table.setItem(i, 0, QTableWidgetItem(str(row[0])))
            table.setItem(i, 1, QTableWidgetItem(str(row[1])))
            table.setItem(i, 2, QTableWidgetItem(str(row[2])))
            table.setItem(i, 3, QTableWidgetItem(str(row[3])))

        table.resizeColumnsToContents()
        layout.addWidget(table)

        btns = QDialogButtonBox(QDialogButtonBox.Close)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

class DLSSettingsDialog(QDialog):
    def __init__(self, parent=None, algorithm="DLS", default_limit=10):
        super().__init__(parent)
        self.setWindowTitle(f"{algorithm} Settings")
        self.setModal(True)
        self.algorithm = algorithm
        self.setFixedSize(300, 180)

        layout = QVBoxLayout(self)

        if algorithm == "DLS":
            layout.addWidget(QLabel("Depth Limited Search Settings"))
            layout.addWidget(QLabel("Set depth limit:"))

            self.limit_slider = QSlider(Qt.Horizontal)
            self.limit_slider.setRange(1, 50)
            self.limit_slider.setValue(default_limit)
            layout.addWidget(self.limit_slider)

            self.limit_label = QLabel(f"Depth Limit: {default_limit}")
            layout.addWidget(self.limit_label)

            self.limit_slider.valueChanged.connect(
                lambda v: self.limit_label.setText(f"Depth Limit: {v}")
            )

        elif algorithm == "IDS":
            layout.addWidget(QLabel("Iterative Deepening Search Settings"))
            layout.addWidget(QLabel("Set maximum depth:"))

            self.maxdepth_slider = QSlider(Qt.Horizontal)
            self.maxdepth_slider.setRange(1, 100)
            self.maxdepth_slider.setValue(50)
            layout.addWidget(self.maxdepth_slider)

            self.maxdepth_label = QLabel("Max Depth: 50")
            layout.addWidget(self.maxdepth_label)

            self.maxdepth_slider.valueChanged.connect(
                lambda v: self.maxdepth_label.setText(f"Max Depth: {v}")
            )

        elif algorithm == "Hill Climbing":
            layout.addWidget(QLabel("Hill Climbing Settings"))
            layout.addWidget(QLabel("Set maximum iterations:"))

            self.iterations_slider = QSlider(Qt.Horizontal)
            self.iterations_slider.setRange(100, 5000)
            self.iterations_slider.setValue(default_limit if default_limit else 1000)
            layout.addWidget(self.iterations_slider)

            self.iterations_label = QLabel(f"Max Iterations: {default_limit if default_limit else 1000}")
            layout.addWidget(self.iterations_label)

            self.iterations_slider.valueChanged.connect(
                lambda v: self.iterations_label.setText(f"Max Iterations: {v}")
            )

        elif algorithm == "Beam Search":
            layout.addWidget(QLabel("Beam Search Settings"))
            layout.addWidget(QLabel("Set beam width:"))

            self.beam_slider = QSlider(Qt.Horizontal)
            self.beam_slider.setRange(1, 10)
            self.beam_slider.setValue(default_limit if default_limit else 2)
            layout.addWidget(self.beam_slider)

            self.beam_label = QLabel(f"Beam Width: {default_limit if default_limit else 2}")
            layout.addWidget(self.beam_label)

            self.beam_slider.valueChanged.connect(
                lambda v: self.beam_label.setText(f"Beam Width: {v}")
            )

        layout.addStretch()

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

    def get_settings(self):
        if self.algorithm == "DLS":
            return {"limit": self.limit_slider.value()}
        elif self.algorithm == "IDS":
            return {"max_depth": self.maxdepth_slider.value()}
        elif self.algorithm == "Hill Climbing":
            return {"max_iterations": self.iterations_slider.value()}
        elif self.algorithm == "Beam Search":
            return {"beam_width": self.beam_slider.value()}
        return {}

class AIAgentDialog(QDialog):
    def __init__(self, tree_structure, start, goal, parent=None):
        super().__init__(parent)
        self.setWindowTitle("AI Agent Analysis")
        self.setFixedSize(500, 400)

        layout = QVBoxLayout(self)

        title = QLabel("🤖 AI Agent Analysis")
        title.setStyleSheet("""
            QLabel {
                color: #0066cc;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                background-color: #f0f8ff;
                border: 1px solid #cce0ff;
                border-radius: 6px;
                text-align: center;
            }
        """)
        layout.addWidget(title)

        analysis = self.analyze_tree(tree_structure, start, goal)

        analysis_text = QLabel("📊 Tree Analysis Results:")
        analysis_text.setStyleSheet("font-weight: bold; color: #333; margin-top: 10px;")
        layout.addWidget(analysis_text)

        analysis_details = QLabel(
            f"• Total Nodes: {analysis['total_nodes']}\n"
            f"• Total Edges: {analysis['total_edges']}\n"
            f"• Levels: {analysis['levels']}\n"
            f"• Branching Factor: {analysis['branching_factor']:.2f}"
        )
        analysis_details.setStyleSheet("padding-left: 20px; color: #555; background-color: #f9f9f9; padding: 8px; border-radius: 4px;")
        layout.addWidget(analysis_details)

        rec_text = QLabel("💡 AI Agent Recommendations:")
        rec_text.setStyleSheet("font-weight: bold; color: #333; margin-top: 10px;")
        layout.addWidget(rec_text)

        scroll_container = QWidget()
        scroll_layout = QVBoxLayout(scroll_container)

        for i, rec in enumerate(analysis['recommendations'], 1):
            rec_label = QLabel(f"{i}. {rec}")
            rec_label.setStyleSheet("""
                QLabel {
                    padding: 6px;
                    margin: 2px;
                    background-color: #f9f9f9;
                    border: 1px solid #e0e0e0;
                    border-radius: 4px;
                    color: #444;
                }
            """)
            rec_label.setWordWrap(True)
            scroll_layout.addWidget(rec_label)

        scroll_layout.addStretch()
        scroll_area = QScrollArea()
        scroll_area.setWidget(scroll_container)
        scroll_area.setWidgetResizable(True)
        scroll_area.setMaximumHeight(120)
        layout.addWidget(scroll_area)

        summary = QLabel(analysis['summary'])
        summary.setStyleSheet("""
            QLabel {
                padding: 10px;
                margin-top: 10px;
                background-color: #e8f5e9;
                border: 1px solid #c8e6c9;
                border-radius: 6px;
                color: #2e7d32;
                font-weight: bold;
            }
        """)
        summary.setWordWrap(True)
        layout.addWidget(summary)

        layout.addStretch()

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Close)
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

    def analyze_tree(self, tree_structure, start, goal):
        total_nodes = len(tree_structure['nodes'])
        total_edges = len(tree_structure['edges'])
        levels = len(tree_structure.get('levels', {}))
        
        branching_sum = 0
        for node in tree_structure['nodes'].values():
            branching_sum += len(node['children'])
        branching_factor = branching_sum / total_nodes if total_nodes > 0 else 0
        
        recommendations = []
        
        if total_nodes > 20:
            recommendations.append("Large tree - consider using BFS for optimal path")
        elif total_nodes < 10:
            recommendations.append("Small tree - DFS or BFS will work efficiently")
        
        if branching_factor > 2.5:
            recommendations.append("High branching factor - BFS might be memory intensive")
        
        if not start or not goal:
            recommendations.append("Start or goal not set - set both to run algorithms")
        else:
            recommendations.append(f"Path search: {start} → {goal}")
        
        if not start or not goal:
            suggested_algo = "N/A - Set start and goal first"
        elif total_nodes > 15:
            suggested_algo = "BFS (optimal for tree structures)"
        else:
            suggested_algo = "DFS (efficient for small trees)"
        
        return {
            'total_nodes': total_nodes,
            'total_edges': total_edges,
            'levels': levels,
            'branching_factor': branching_factor,
            'recommendations': recommendations,
            'summary': f"Suggested Algorithm: {suggested_algo}"
        }

def tree_neighbors(tree_structure, node):
    neighbors = []
    for edge in tree_structure['edges']:
        if len(edge) == 3:
            parent, child, cost = edge
        else:
            parent, child = edge
            cost = 1
            
        if parent == node:
            neighbors.append((child, cost))
        elif child == node:
            neighbors.append((parent, cost))
    return neighbors

def tree_bfs_generator(tree_structure, start, goal, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
        
    q = deque([start])
    parent = {start: None}
    visited = set([start])
    yield ("visit", start)
    
    while q:
        cur = q.popleft()
        yield ("expand", cur)
        
        if cur == goal:
            path = []
            n = cur
            while n is not None:
                path.append(n)
                n = parent[n]
            path.reverse()
            yield ("path", path)
            return
            
        for nb, _ in tree_neighbors(tree_structure, cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                q.append(nb)
                yield ("visit", nb)
                yield ("frontier", nb)
    
    yield ("not_found", None)

def tree_dfs_generator(tree_structure, start, goal, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
        
    stack = [(start, None)]
    visited = set()
    path_stack = []
    
    while stack:
        cur, cur_parent = stack.pop()
        
        if cur not in visited:
            visited.add(cur)
            yield ("visit", cur)
            
            if cur_parent is not None:
                while path_stack and path_stack[-1] != cur_parent:
                    path_stack.pop()
                path_stack.append(cur)
            
            yield ("expand", cur)
            
            if cur == goal:
                path = path_stack.copy()
                yield ("path", path)
                return
            
            neighbors = tree_neighbors(tree_structure, cur)
            
            for nb, _ in reversed(neighbors):
                if nb not in visited:
                    stack.append((nb, cur))
                    yield ("frontier", nb)
    
    yield ("not_found", None)

def tree_ucs_generator(tree_structure, start, goal, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
        
    pq = []
    heapq.heappush(pq, (0, start))
    parent = {start: None}
    cost_so_far = {start: 0}
    
    if canvas:
        canvas.clear_costs()
        canvas.update_node_cost(start, 0)
    
    yield ("visit", start)
    
    while pq:
        cost, cur = heapq.heappop(pq)
        yield ("expand", cur)
        
        if cur == goal:
            path = []
            n = cur
            while n is not None:
                path.append(n)
                n = parent[n]
            path.reverse()
            yield ("path", path)
            return
            
        for nb, edge_cost in tree_neighbors(tree_structure, cur):
            new_cost = cost + edge_cost
            
            if canvas:
                canvas.update_node_cost(nb, new_cost)
            
            if nb not in cost_so_far or new_cost < cost_so_far[nb]:
                cost_so_far[nb] = new_cost
                parent[nb] = cur
                heapq.heappush(pq, (new_cost, nb))
                yield ("visit", nb)
                yield ("frontier", nb)
    
    yield ("not_found", None)

def tree_greedy_generator(tree_structure, start, goal, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
        
    def heuristic(node, goal):
        node_level = tree_structure['nodes'][node]['level'] if node in tree_structure['nodes'] else 0
        goal_level = tree_structure['nodes'][goal]['level'] if goal in tree_structure['nodes'] else 0
        return abs(node_level - goal_level)
    
    pq = []
    heapq.heappush(pq, (heuristic(start, goal), start))
    parent = {start: None}
    visited = set([start])
    
    if canvas:
        canvas.clear_costs()
        canvas.update_node_cost(start, heuristic(start, goal))
    
    yield ("visit", start)
    
    while pq:
        h, cur = heapq.heappop(pq)
        yield ("expand", cur)
        
        if cur == goal:
            path = []
            n = cur
            while n is not None:
                path.append(n)
                n = parent[n]
            path.reverse()
            yield ("path", path)
            return
            
        for nb, edge_cost in tree_neighbors(tree_structure, cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                heuristic_value = heuristic(nb, goal)
                heapq.heappush(pq, (heuristic_value, nb))
                
                if canvas:
                    canvas.update_node_cost(nb, heuristic_value)
                
                yield ("visit", nb)
                yield ("frontier", nb)
    
    yield ("not_found", None)

def tree_astar_generator(tree_structure, start, goal, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
        
    def heuristic(node, goal):
        node_level = tree_structure['nodes'][node]['level'] if node in tree_structure['nodes'] else 0
        goal_level = tree_structure['nodes'][goal]['level'] if goal in tree_structure['nodes'] else 0
        return abs(node_level - goal_level)
    
    pq = []
    gscore = {start: 0}
    fscore = {start: heuristic(start, goal)}
    heapq.heappush(pq, (fscore[start], start))
    parent = {start: None}
    
    if canvas:
        canvas.clear_costs()
        canvas.update_node_cost(start, fscore[start])
    
    yield ("visit", start)
    
    while pq:
        f, cur = heapq.heappop(pq)
        yield ("expand", cur)
        
        if cur == goal:
            path = []
            n = cur
            while n is not None:
                path.append(n)
                n = parent[n]
            path.reverse()
            yield ("path", path)
            return
        
        for nb, edge_cost in tree_neighbors(tree_structure, cur):
            tentative_g = gscore[cur] + edge_cost
            
            if nb not in gscore or tentative_g < gscore[nb]:
                gscore[nb] = tentative_g
                fscore[nb] = tentative_g + heuristic(nb, goal)
                parent[nb] = cur
                heapq.heappush(pq, (fscore[nb], nb))
                
                if canvas:
                    canvas.update_node_cost(nb, fscore[nb])
                
                yield ("visit", nb)
                yield ("frontier", nb)
    
    yield ("not_found", None)

def tree_dls_generator(tree_structure, start, goal, limit=10, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
    
    def dls_recursive(node, depth, parent, visited, path):
        if depth > limit:
            return None
        
        if node == goal:
            return path + [node]
        
        if node not in visited:
            visited.add(node)
            yield ("visit", node)
            yield ("expand", node)
        
        for nb, _ in tree_neighbors(tree_structure, node):
            if nb not in visited:
                result = yield from dls_recursive(nb, depth + 1, node, visited, path + [node])
                if result is not None:
                    return result
                yield ("frontier", nb)
        
        return None
    
    visited = set()
    result = yield from dls_recursive(start, 0, None, visited, [])
    
    if result:
        yield ("path", result)
    else:
        yield ("not_found", None)

def tree_ids_generator(tree_structure, start, goal, max_depth=50, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
    
    for depth in range(max_depth + 1):
        yield ("new_depth", depth)
        
        stack = [(start, 0, [start])]
        visited = set()
        
        while stack:
            cur, cur_depth, path = stack.pop()
            
            if cur not in visited:
                visited.add(cur)
                yield ("visit", cur)
            
            yield ("expand", cur)
            
            if cur == goal:
                yield ("path", path)
                return
            
            if cur_depth < depth:
                for nb, _ in tree_neighbors(tree_structure, cur):
                    if nb not in visited:
                        stack.append((nb, cur_depth + 1, path + [nb]))
                        yield ("frontier", nb)
    
    yield ("not_found", None)

def tree_beam_search_generator(tree_structure, start, goal, beam_width=2, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
    
    def heuristic(node, goal):
        node_level = tree_structure['nodes'][node]['level'] if node in tree_structure['nodes'] else 0
        goal_level = tree_structure['nodes'][goal]['level'] if goal in tree_structure['nodes'] else 0
        return abs(node_level - goal_level)
    
    current_level = [start]
    parent = {start: None}
    visited = set([start])
    
    yield ("visit", start)
    
    while current_level:
        next_level = []
        
        for node in current_level:
            yield ("expand", node)
            
            if node == goal:
                path = []
                n = node
                while n is not None:
                    path.append(n)
                    n = parent[n]
                path.reverse()
                yield ("path", path)
                return
        
        all_children = []
        for node in current_level:
            for nb, edge_cost in tree_neighbors(tree_structure, node):
                if nb not in visited:
                    visited.add(nb)
                    parent[nb] = node
                    all_children.append((heuristic(nb, goal), nb))
                    yield ("visit", nb)
        
        all_children.sort(key=lambda x: x[0])
        next_level = [child for _, child in all_children[:beam_width]]
        
        for child in next_level:
            yield ("frontier", child)
        
        current_level = next_level
    
    yield ("not_found", None)

def tree_hill_climbing_generator(tree_structure, start, goal, max_iterations=1000, canvas=None):
    if start is None or goal is None:
        yield ("not_found", None)
        return
    
    def heuristic(node, goal):
        node_level = tree_structure['nodes'][node]['level'] if node in tree_structure['nodes'] else 0
        goal_level = tree_structure['nodes'][goal]['level'] if goal in tree_structure['nodes'] else 0
        return abs(node_level - goal_level)
    
    current = start
    visited = set([start])
    path = [start]
    
    yield ("visit", start)
    
    iteration = 0
    while current != goal and iteration < max_iterations:
        yield ("expand", current)
        
        neighbors_list = []
        for nb, edge_cost in tree_neighbors(tree_structure, current):
            if nb not in visited:
                neighbors_list.append((heuristic(nb, goal), nb))
        
        if not neighbors_list:
            break
            
        neighbors_list.sort(key=lambda x: x[0])
        best_score, best_neighbor = neighbors_list[0]
        
        current_score = heuristic(current, goal)
        if best_score >= current_score:
            break
            
        visited.add(best_neighbor)
        current = best_neighbor
        path.append(current)
        
        yield ("visit", best_neighbor)
        yield ("frontier", best_neighbor)
        iteration += 1
    
    if current == goal:
        yield ("path", path)
    else:
        yield ("not_found", None)

def neighbors(grid, r, c):
    rows = len(grid)
    cols = len(grid[0])
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 1:
            yield (nr, nc)

def bfs_generator(grid, start, goal):
    q = deque([start])
    parent = {}
    visited = set([start])
    yield ("visit", start)
    while q:
        cur = q.popleft()
        yield ("expand", cur)
        if cur == goal:
            path = []
            n = cur
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()
            yield ("path", path)
            return
        for nb in neighbors(grid, *cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                q.append(nb)
                yield ("visit", nb)
                yield ("frontier", nb)
    yield ("not_found", None)

def dfs_generator(grid, start, goal):
    stack = [start]
    parent = {}
    visited = set([start])
    yield ("visit", start)
    while stack:
        cur = stack.pop()
        yield ("expand", cur)
        if cur == goal:
            path = []
            n = cur
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()
            yield ("path", path)
            return
        for nb in neighbors(grid, *cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                stack.append(nb)
                yield ("visit", nb)
                yield ("frontier", nb)
    yield ("not_found", None)

def ucs_generator(grid, start, goal):
    pq = []
    heapq.heappush(pq, (0, start))
    parent = {}
    cost_so_far = {start: 0}
    yield ("visit", start)
    while pq:
        cost, cur = heapq.heappop(pq)
        yield ("expand", cur)
        if cur == goal:
            path = []
            n = cur
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()
            yield ("path", path)
            return
        for nr, nc in neighbors(grid, *cur):
            nb = (nr, nc)
            new_cost = cost + 1
            if nb not in cost_so_far or new_cost < cost_so_far[nb]:
                cost_so_far[nb] = new_cost
                parent[nb] = cur
                heapq.heappush(pq, (new_cost, nb))
                yield ("visit", nb)
                yield ("frontier", nb)
    yield ("not_found", None)

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def greedy_generator(grid, start, goal):
    pq = []
    heapq.heappush(pq, (manhattan(start, goal), start))
    parent = {}
    visited = set([start])
    yield ("visit", start)
    while pq:
        h, cur = heapq.heappop(pq)
        yield ("expand", cur)
        if cur == goal:
            path = []
            n = cur
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()
            yield ("path", path)
            return
        for nb in neighbors(grid, *cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                heapq.heappush(pq, (manhattan(nb, goal), nb))
                yield ("visit", nb)
                yield ("frontier", nb)
    yield ("not_found", None)

def astar_generator(grid, start, goal):
    pq = []
    gscore = {start: 0}
    fscore = {start: manhattan(start, goal)}
    heapq.heappush(pq, (fscore[start], start))
    parent = {}
    yield ("visit", start)
    while pq:
        f, cur = heapq.heappop(pq)
        yield ("expand", cur)
        if cur == goal:
            path = []
            n = cur
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()
            yield ("path", path)
            return
        for nb in neighbors(grid, *cur):
            tentative_g = gscore[cur] + 1
            if nb not in gscore or tentative_g < gscore[nb]:
                gscore[nb] = tentative_g
                fscore[nb] = tentative_g + manhattan(nb, goal)
                parent[nb] = cur
                heapq.heappush(pq, (fscore[nb], nb))
                yield ("visit", nb)
                yield ("frontier", nb)
    yield ("not_found", None)

def dls_generator(grid, start, goal, limit=10):
    stack = [(start, 0)]
    parent = {}
    visited = set([start])
    yield ("visit", start)

    while stack:
        cur, depth = stack.pop()
        yield ("expand", cur)

        if cur == goal:
            path = []
            n = cur
            while n in parent:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()
            yield ("path", path)
            return

        if depth >= limit:
            continue

        for nb in neighbors(grid, *cur):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = cur
                stack.append((nb, depth + 1))
                yield ("visit", nb)
                yield ("frontier", nb)

    yield ("not_found", None)

def ids_generator(grid, start, goal, max_depth=50):
    depth = 0
    total_visited = set()

    while depth <= max_depth:
        stack = [(start, 0)]
        parent = {}
        visited = set([start])
        depth_limit = depth

        yield ("new_depth", depth)

        while stack:
            cur, cur_depth = stack.pop()

            if cur not in total_visited:
                total_visited.add(cur)
                yield ("visit", cur)

            yield ("expand", cur)

            if cur == goal:
                path = []
                n = cur
                while n in parent:
                    path.append(n)
                    n = parent[n]
                path.append(start)
                path.reverse()
                yield ("path", path)
                return

            if cur_depth >= depth_limit:
                continue

            neighbors_list = list(neighbors(grid, *cur))
            for nb in reversed(neighbors_list):
                if nb not in visited:
                    visited.add(nb)
                    parent[nb] = cur
                    stack.append((nb, cur_depth + 1))
                    if nb not in total_visited:
                        yield ("visit", nb)
                        yield ("frontier", nb)

        depth += 1

    yield ("not_found", None)

def hill_climbing_generator(grid, start, goal, max_iterations=1000):
    current = start
    parent = {}
    visited = set([start])
    yield ("visit", start)
    
    iteration = 0
    while current != goal and iteration < max_iterations:
        yield ("expand", current)
        
        neighbors_list = list(neighbors(grid, *current))
        if not neighbors_list:
            break
            
        best_neighbor = None
        best_score = float('inf')
        
        for nb in neighbors_list:
            if nb not in visited:
                score = manhattan(nb, goal)
                if score < best_score:
                    best_score = score
                    best_neighbor = nb
        
        if best_neighbor is None:
            for nb in neighbors_list:
                if nb not in visited:
                    best_neighbor = nb
                    break
        
        if best_neighbor is None:
            break
            
        visited.add(best_neighbor)
        parent[best_neighbor] = current
        current = best_neighbor
        
        yield ("visit", best_neighbor)
        yield ("frontier", best_neighbor)
        iteration += 1
    
    if current == goal:
        path = []
        n = current
        while n in parent:
            path.append(n)
            n = parent[n]
        path.append(start)
        path.reverse()
        yield ("path", path)
    else:
        yield ("not_found", None)

def beam_search_generator(grid, start, goal, beam_width=2):
    current_level = [start]
    parent = {start: None}
    visited = set([start])
    yield ("visit", start)
    
    while current_level:
        next_level = []
        
        for node in current_level:
            yield ("expand", node)
            
            if node == goal:
                path = []
                n = node
                while n is not None:
                    path.append(n)
                    n = parent[n]
                path.reverse()
                yield ("path", path)
                return
        
        children = []
        for node in current_level:
            for nb in neighbors(grid, *node):
                if nb not in visited:
                    visited.add(nb)
                    parent[nb] = node
                    children.append(nb)
                    yield ("visit", nb)
        
        scored_children = [(manhattan(child, goal), child) for child in children]
        scored_children.sort(key=lambda x: x[0])
        
        next_level = [child for _, child in scored_children[:beam_width]]
        
        for child in next_level:
            yield ("frontier", child)
        
        current_level = next_level
    
    yield ("not_found", None)

def dls_wrapper_generator(grid, start, goal, limit=10):
    return dls_generator(grid, start, goal, limit)

def ids_wrapper_generator(grid, start, goal, max_depth=50):
    return ids_generator(grid, start, goal, max_depth)

def hill_climbing_wrapper_generator(grid, start, goal, max_iterations=1000):
    return hill_climbing_generator(grid, start, goal, max_iterations)

def beam_search_wrapper_generator(grid, start, goal, beam_width=2):
    return beam_search_generator(grid, start, goal, beam_width)

GRID_ALGO_MAP = {
    "BFS": bfs_generator,
    "DFS": dfs_generator,
    "UCS": ucs_generator,
    "Greedy": greedy_generator,
    "A*": astar_generator,
    "DLS": dls_wrapper_generator,
    "IDS": ids_wrapper_generator,
    "Hill Climbing": hill_climbing_wrapper_generator,
    "Beam Search": beam_search_wrapper_generator
}

TREE_ALGO_MAP = {
    "BFS": tree_bfs_generator,
    "DFS": tree_dfs_generator,
    "UCS": tree_ucs_generator,
    "Greedy": tree_greedy_generator,
    "A*": tree_astar_generator,
    "DLS": tree_dls_generator,
    "IDS": tree_ids_generator,
    "Hill Climbing": tree_hill_climbing_generator,
    "Beam Search": tree_beam_search_generator
}

PUZZLE_ALGO_MAP = {
    "BFS": "BFS",
    "DFS": "DFS", 
    "UCS": "UCS",
    "DLS": "DLS",
    "IDS": "IDS",
    "A*": "A*",
    "Greedy": "Greedy",
    "Beam Search": "Beam Search",
    "Hill Climbing": "Hill Climbing"
}

def analyze_map(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])
    total = rows * cols
    walls = sum(1 for r in range(rows) for c in range(cols) if grid[r][c] == 1)
    wall_ratio = walls / total
    dist = manhattan(start, goal) if start and goal else None

    narrow_score = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                free = sum(1 for _ in neighbors(grid, r, c))
                if free <= 2:
                    narrow_score += 1
    narrow_ratio = narrow_score / total

    suggestion = "A*"
    reasons = []
    dls_recommended = False
    ids_recommended = False

    if dist is not None and dist > 15:
        suggestion = "IDS"
        reasons.append(f"Large search space (distance {dist}) - IDS combines benefits of BFS and DFS")
        ids_recommended = True
    elif wall_ratio > 0.35:
        suggestion = "A*"
        reasons.append(f"High obstacle density ({wall_ratio * 100:.1f}%) - heuristic helps.")
    elif narrow_ratio > 0.25:
        suggestion = "UCS"
        reasons.append(f"Many narrow corridors ({narrow_ratio * 100:.1f}%) — uniform-cost avoids bad greedy choices.")
    elif dist is not None and dist > (rows + cols) / 4:
        suggestion = "Greedy"
        reasons.append(f"Goal is relatively far (Manhattan {dist}) — greedy can find route quickly but may not be optimal.")
    else:
        suggestion = "BFS"
        reasons.append("Low obstacles and short distance — BFS is simple and reliable.")

    branching_est = sum(
        sum(1 for _ in neighbors(grid, r, c)) for r in range(rows) for c in range(cols) if grid[r][c] != 1) / (
                                total - walls + 1)

    if branching_est > 2.5 and dist is not None and dist > 10:
        reasons.append(f"High branching factor ({branching_est:.2f}) - consider IDS for memory efficiency")

    return {
        "wall_ratio": wall_ratio,
        "narrow_ratio": narrow_ratio,
        "distance": dist,
        "branching": branching_est,
        "suggestion": suggestion,
        "reasons": reasons,
        "dls_recommended": dls_recommended,
        "ids_recommended": ids_recommended
    }

def run_ai_agent(grid, start, goal):
    analysis = analyze_map(grid, start, goal)

    recommendations = []
    recommendations.append(f"**Recommended Algorithm:** {analysis['suggestion']}")

    if analysis['wall_ratio'] > 0.4:
        recommendations.append("**Optimization:** Consider removing some walls to reduce complexity")

    if analysis['distance'] is not None and analysis['distance'] > 20:
        recommendations.append("**Optimization:** Path is long - consider intermediate checkpoints")

    if analysis['branching'] > 2.5:
        recommendations.append("**Performance:** High branching factor - search may be slower")

    alternatives = []
    if analysis['suggestion'] != "A*":
        alternatives.append("A* (usually optimal for most cases)")
    if analysis['suggestion'] != "IDS" and analysis['distance'] > 15:
        alternatives.append("IDS (memory efficient for deep searches)")
    if analysis['distance'] is not None and analysis['distance'] < 30:
        alternatives.append("Hill Climbing (local search for convex spaces)")
    if analysis['branching'] > 2.0 and analysis['distance'] < 25:
        alternatives.append("Beam Search (memory-efficient best-first)")

    if alternatives:
        recommendations.append(f"**Alternatives:** {', '.join(alternatives)}")

    report = {
        "analysis": analysis,
        "recommendations": recommendations,
        "summary": f"AI Agent Analysis Complete: {analysis['suggestion']} is recommended for this configuration."
    }

    return report

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Algorithms Visualizer - Complete Version with 8-Puzzle")
        self.setMinimumSize(1400, 900)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(4, 4, 4, 4)
        main_layout.setSpacing(4)

        left_container = QWidget()
        left_layout = QVBoxLayout(left_container)
        left_layout.setContentsMargins(2, 2, 2, 2)

        self.canvas_container = QWidget()
        self.canvas_layout = QGridLayout(self.canvas_container)
        self.canvas_layout.setContentsMargins(2, 2, 2, 2)
        self.canvas_layout.setSpacing(4)

        self.current_canvas_type = "grid"
        self.grid_canvas = Canvas(rows=30, cols=30, cell=20, view_mode="Maze")
        self.grid_canvas.start_goal_changed.connect(self.on_start_goal_changed)
        
        self.tree_canvas = TreeCanvas()
        self.tree_canvas.start_goal_changed.connect(self.on_start_goal_changed)
        
        self.puzzle_canvas = PuzzleCanvas()
        self.puzzle_canvas.start_goal_changed.connect(self.on_start_goal_changed)
        
        self.canvas_layout.addWidget(self.grid_canvas, 0, 0)
        self.current_canvas = self.grid_canvas

        left_layout.addWidget(self.canvas_container)
        main_layout.addWidget(left_container, 3)

        right_container = QWidget()
        right_container.setMaximumWidth(400)
        right_layout = QVBoxLayout(right_container)
        right_layout.setContentsMargins(6, 6, 6, 6)
        right_layout.setSpacing(8)

        view_group = QGroupBox("View Mode")
        view_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #99ccff;
                border-radius: 4px;
                margin-top: 6px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #0066cc;
            }
        """)
        view_layout = QVBoxLayout(view_group)
        view_layout.setSpacing(6)

        self.dropdown_btn = DropdownButton("Select View Mode")
        self.dropdown_btn.add_items(["Maze", "8-Puzzle", "Tree"])
        self.dropdown_btn.selection_changed.connect(self.on_view_mode_selected)
        view_layout.addWidget(self.dropdown_btn)

        self.current_view_label = QLabel("Current: Maze")
        self.current_view_label.setStyleSheet("""
            QLabel {
                color: #0066cc;
                font-weight: bold;
                padding: 6px;
                background-color: #f0f8ff;
                border: 1px solid #cce0ff;
                border-radius: 4px;
                text-align: center;
            }
        """)
        view_layout.addWidget(self.current_view_label)
        right_layout.addWidget(view_group)

        self.puzzle_tools_group = QGroupBox("🧩 8-Puzzle Tools")
        self.puzzle_tools_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #ff99cc;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #cc0066;
            }
        """)
        puzzle_tools_layout = QVBoxLayout(self.puzzle_tools_group)
        puzzle_tools_layout.setSpacing(4)

        puzzle_row1 = QWidget()
        puzzle_row1_layout = QHBoxLayout(puzzle_row1)
        puzzle_row1_layout.setSpacing(4)
        puzzle_row1_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_puzzle_random = IconButton("randomize", "Randomize")
        self.btn_puzzle_reset = IconButton("reset", "Reset")
        
        puzzle_row1_layout.addWidget(self.btn_puzzle_random)
        puzzle_row1_layout.addWidget(self.btn_puzzle_reset)
        puzzle_tools_layout.addWidget(puzzle_row1)

        puzzle_row2 = QWidget()
        puzzle_row2_layout = QHBoxLayout(puzzle_row2)
        puzzle_row2_layout.setSpacing(4)
        puzzle_row2_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_puzzle_step = IconButton("step_forward", "Step")
        self.btn_puzzle_back = IconButton("step_backward", "Back")
        self.btn_puzzle_play = IconButton("start_algo", "Play")
        self.btn_puzzle_pause = IconButton("stop", "Pause")
        
        puzzle_row2_layout.addWidget(self.btn_puzzle_step)
        puzzle_row2_layout.addWidget(self.btn_puzzle_back)
        puzzle_row2_layout.addWidget(self.btn_puzzle_play)
        puzzle_row2_layout.addWidget(self.btn_puzzle_pause)
        puzzle_tools_layout.addWidget(puzzle_row2)
        
        self.puzzle_tools_group.setVisible(False)
        right_layout.addWidget(self.puzzle_tools_group)

        self.tree_tools_group = QGroupBox("🌳 Tree Tools")
        self.tree_tools_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #99cc99;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #006600;
            }
        """)
        tree_tools_layout = QVBoxLayout(self.tree_tools_group)
        tree_tools_layout.setSpacing(4)

        row1_tree = QWidget()
        row1_tree_layout = QHBoxLayout(row1_tree)
        row1_tree_layout.setSpacing(4)
        row1_tree_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_tree_start = IconButton("start", "Start")
        self.btn_tree_goal = IconButton("goal", "Goal")
        
        row1_tree_layout.addWidget(self.btn_tree_start)
        row1_tree_layout.addWidget(self.btn_tree_goal)
        tree_tools_layout.addWidget(row1_tree)

        row2_tree = QWidget()
        row2_tree_layout = QHBoxLayout(row2_tree)
        row2_tree_layout.setSpacing(4)
        row2_tree_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_tree_add_node = IconButton("add_node", "Add Node")
        self.btn_tree_remove_node = IconButton("remove_node", "Remove Node")
        self.btn_tree_add_edge = IconButton("add_edge", "Add Edge")
        self.btn_tree_reset = IconButton("reset", "Reset Tree")
        
        row2_tree_layout.addWidget(self.btn_tree_add_node)
        row2_tree_layout.addWidget(self.btn_tree_remove_node)
        row2_tree_layout.addWidget(self.btn_tree_add_edge)
        row2_tree_layout.addWidget(self.btn_tree_reset)
        tree_tools_layout.addWidget(row2_tree)
        
        self.tree_tools_group.setVisible(False)
        right_layout.addWidget(self.tree_tools_group)

        self.tools_group = QGroupBox("📐 Grid Tools")
        self.tools_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #ffcc99;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #cc6600;
            }
        """)
        tools_layout = QVBoxLayout(self.tools_group)
        tools_layout.setSpacing(4)

        row1_tools = QWidget()
        row1_tools_layout = QHBoxLayout(row1_tools)
        row1_tools_layout.setSpacing(4)
        row1_tools_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_start_point = IconButton("start", "Start")
        self.btn_goal_point = IconButton("goal", "Goal")
        self.btn_wall = IconButton("wall", "Wall")
        
        row1_tools_layout.addWidget(self.btn_start_point)
        row1_tools_layout.addWidget(self.btn_goal_point)
        row1_tools_layout.addWidget(self.btn_wall)
        tools_layout.addWidget(row1_tools)

        row2_tools = QWidget()
        row2_tools_layout = QHBoxLayout(row2_tools)
        row2_tools_layout.setSpacing(4)
        row2_tools_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_drag = IconButton("drag", "Drag")
        self.btn_delete = IconButton("delete", "Delete All")
        
        row2_tools_layout.addWidget(self.btn_drag)
        row2_tools_layout.addWidget(self.btn_delete)
        tools_layout.addWidget(row2_tools)
        right_layout.addWidget(self.tools_group)

        algo_group = QGroupBox("Algorithm Controls")
        algo_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #99cc99;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #006600;
            }
        """)
        algo_layout = QVBoxLayout(algo_group)
        algo_layout.setSpacing(6)

        self.algo_combo = QComboBox()
        self.algo_combo.addItems(list(GRID_ALGO_MAP.keys()))
        self.algo_combo.setStyleSheet("""
            QComboBox {
                padding: 6px;
                border: 1px solid #cccccc;
                border-radius: 4px;
                background-color: white;
                font-size: 11px;
                min-height: 30px;
            }
            QComboBox::drop-down {
                border: none;
                width: 25px;
            }
        """)
        algo_layout.addWidget(self.algo_combo)

        control_row = QWidget()
        control_layout = QHBoxLayout(control_row)
        control_layout.setSpacing(4)
        control_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_start = IconButton("start_algo", "Start")
        self.btn_continue = IconButton("continue", "Continue")
        self.btn_reset = IconButton("reset", "Reset")
        self.btn_stop = IconButton("stop", "Stop")
        
        control_layout.addWidget(self.btn_start)
        control_layout.addWidget(self.btn_continue)
        control_layout.addWidget(self.btn_reset)
        control_layout.addWidget(self.btn_stop)
        algo_layout.addWidget(control_row)
        right_layout.addWidget(algo_group)

        vis_group = QGroupBox("Visualization Settings")
        vis_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #cc99ff;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #6600cc;
            }
        """)
        vis_layout = QVBoxLayout(vis_group)
        vis_layout.setSpacing(6)

        vis_layout.addWidget(QLabel("Mode:"))
        self.view_combo = QComboBox()
        self.view_combo.addItems(["Step-By-Step", "Fast"])
        self.view_combo.setStyleSheet("""
            QComboBox {
                padding: 6px;
                border: 1px solid #cccccc;
                border-radius: 4px;
                background-color: white;
                font-size: 11px;
            }
        """)
        vis_layout.addWidget(self.view_combo)

        speed_widget = QWidget()
        speed_layout = QHBoxLayout(speed_widget)
        speed_layout.setContentsMargins(0, 0, 0, 0)
        speed_layout.setSpacing(8)
        
        speed_label = QLabel("Speed (ms):")
        speed_label.setFixedWidth(70)
        speed_layout.addWidget(speed_label)
        
        self.speed_slider = QSlider(Qt.Horizontal)
        self.speed_slider.setRange(1, 100)
        self.speed_slider.setValue(20)
        self.speed_slider.setFixedHeight(20)
        speed_layout.addWidget(self.speed_slider)
        
        self.speed_value_label = QLabel("20")
        self.speed_value_label.setFixedWidth(40)
        self.speed_value_label.setStyleSheet("color: #0066cc; font-weight: bold;")
        speed_layout.addWidget(self.speed_value_label)
        
        vis_layout.addWidget(speed_widget)
        right_layout.addWidget(vis_group)

        analysis_group = QGroupBox("Analysis & Compare")
        analysis_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #ff99cc;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #cc0066;
            }
        """)
        analysis_layout = QVBoxLayout(analysis_group)
        analysis_layout.setSpacing(6)

        row_compare = QWidget()
        row_compare_layout = QHBoxLayout(row_compare)
        row_compare_layout.setSpacing(4)
        row_compare_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_compare = IconButton("compare", "Compare")
        self.btn_split = IconButton("split", "Split")
        
        row_compare_layout.addWidget(self.btn_compare)
        row_compare_layout.addWidget(self.btn_split)
        analysis_layout.addWidget(row_compare)

        row_ai = QWidget()
        row_ai_layout = QHBoxLayout(row_ai)
        row_ai_layout.setSpacing(4)
        row_ai_layout.setContentsMargins(0, 0, 0, 0)
        
        self.btn_ai = IconButton("ai", "AI Adviser")
        self.btn_ai_agent = IconButton("ai_agent", "AI Agent")
        self.btn_analysis = IconButton("analysis", "Analysis")
        
        row_ai_layout.addWidget(self.btn_ai)
        row_ai_layout.addWidget(self.btn_ai_agent)
        row_ai_layout.addWidget(self.btn_analysis)
        analysis_layout.addWidget(row_ai)
        right_layout.addWidget(analysis_group)

        map_group = QGroupBox("Map Tools")
        map_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #99cccc;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #006666;
            }
        """)
        map_layout = QHBoxLayout(map_group)
        map_layout.setSpacing(4)

        self.btn_add_problem = IconButton("add", "Add Problem")
        self.btn_generate = IconButton("generate", "Generate")
        self.btn_save = IconButton("save", "Save")

        map_layout.addWidget(self.btn_add_problem)
        map_layout.addWidget(self.btn_generate)
        map_layout.addWidget(self.btn_save)
        right_layout.addWidget(map_group)

        status_group = QGroupBox("Status")
        status_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #cccc99;
                border-radius: 4px;
                margin-top: 4px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px 0 4px;
                color: #666600;
            }
        """)
        status_layout = QVBoxLayout(status_group)
        status_layout.setSpacing(6)

        self.status_label = QLabel("Ready")
        self.status_label.setMaximumHeight(80)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #333;
                padding: 8px;
                background-color: #f9f9f9;
                border: 1px solid #e0e0e0;
                border-radius: 4px;
                font-weight: bold;
                font-size: 11px;
                min-height: 40px;
            }
        """)
        self.status_label.setWordWrap(True)
        status_layout.addWidget(self.status_label)

        self.stats_label = QLabel("Stats: -")
        self.stats_label.setStyleSheet("""
            QLabel {
                color: #666;
                padding: 6px;
                background-color: #f5f5f5;
                border: 1px solid #e5e5e5;
                border-radius: 4px;
                font-size: 10px;
            }
        """)
        self.stats_label.setWordWrap(True)
        status_layout.addWidget(self.stats_label)
        right_layout.addWidget(status_group)

        right_layout.addStretch()
        main_layout.addWidget(right_container, 1)

        self.connect_signals()

        self.timer = QTimer()
        self.timer.timeout.connect(self._step_all)
        self.running_gens = {}
        self.paused_gens = {}
        self.running = False
        self.dls_limit = 10
        self.ids_max_depth = 50
        self.hill_climbing_iterations = 1000
        self.beam_width = 2

        self.speed_slider.valueChanged.connect(self.on_speed_changed)
        
        self.is_split_mode = False
        self.split_algorithms = []
        self.split_generators = {}
        self.split_control_widget = None
        
        # Algorithm state tracking
        self.current_generator = None
        self.current_algorithm = None
        self.current_start_time = None
        self.is_paused = False
        
        # Store the last state when pausing
        self.paused_generator_state = None
        self.paused_algorithm = None
        self.paused_canvas_type = None
        self.paused_canvas_state = None

    def on_speed_changed(self, value):
        self.speed_value_label.setText(str(value))
        if self.running:
            self.timer.setInterval(value)

    def connect_signals(self):
        self.btn_start_point.clicked.connect(lambda: self.set_mode_all("start"))
        self.btn_goal_point.clicked.connect(lambda: self.set_mode_all("goal"))
        self.btn_wall.clicked.connect(lambda: self.set_mode_all("wall"))
        self.btn_drag.clicked.connect(lambda: self.set_mode_all("drag"))
        self.btn_delete.clicked.connect(self.delete_all)
        
        self.btn_tree_start.clicked.connect(lambda: self.set_tree_mode("start"))
        self.btn_tree_goal.clicked.connect(lambda: self.set_tree_mode("goal"))
        self.btn_tree_add_node.clicked.connect(lambda: self.set_tree_mode("add_node"))
        self.btn_tree_remove_node.clicked.connect(lambda: self.set_tree_mode("remove_node"))
        self.btn_tree_add_edge.clicked.connect(lambda: self.set_tree_mode("add_edge"))
        self.btn_tree_reset.clicked.connect(self.reset_tree)
        
        self.btn_puzzle_random.clicked.connect(self.randomize_puzzle)
        self.btn_puzzle_reset.clicked.connect(self.reset_puzzle)
        self.btn_puzzle_step.clicked.connect(self.puzzle_next_step)
        self.btn_puzzle_back.clicked.connect(self.puzzle_prev_step)
        self.btn_puzzle_play.clicked.connect(self.puzzle_play)
        self.btn_puzzle_pause.clicked.connect(self.puzzle_pause)
        
        self.btn_add_problem.clicked.connect(self.add_problem_from_file)
        self.btn_generate.clicked.connect(self.generate_maze_all)
        self.btn_save.clicked.connect(self.save_map_dialog)
        
        self.btn_start.clicked.connect(self.start_animate_current)
        self.btn_continue.clicked.connect(self.continue_animation)
        self.btn_reset.clicked.connect(self.reset_all)
        self.btn_stop.clicked.connect(self.stop_all)
        self.btn_ai.clicked.connect(self.show_ai_advice)
        self.btn_ai_agent.clicked.connect(self.solve_with_best_algorithm)
        self.btn_split.clicked.connect(self.do_split_selection)
        self.btn_compare.clicked.connect(self.do_compare)
        self.btn_analysis.clicked.connect(self.show_problem_analysis)

    def puzzle_play(self):
        if self.current_canvas_type == "puzzle":
            self.puzzle_canvas.start_animation()

    def puzzle_pause(self):
        if self.current_canvas_type == "puzzle":
            self.puzzle_canvas.pause_animation()

    def randomize_puzzle(self):
        if self.current_canvas_type == "puzzle":
            self.puzzle_canvas.randomize()
            self.status_label.setText("8-Puzzle randomized")

    def reset_puzzle(self):
        if self.current_canvas_type == "puzzle":
            self.puzzle_canvas.reset_to_start()
            self.status_label.setText("8-Puzzle reset to start state")

    def puzzle_next_step(self):
        if self.current_canvas_type == "puzzle":
            if self.puzzle_canvas.next_step():
                self.status_label.setText(f"Step {self.puzzle_canvas.current_step}")
            else:
                self.status_label.setText("Solution complete!")

    def puzzle_prev_step(self):
        if self.current_canvas_type == "puzzle":
            if self.puzzle_canvas.prev_step():
                self.status_label.setText(f"Step {self.puzzle_canvas.current_step}")
            else:
                self.status_label.setText("At start state")

    def switch_to_puzzle_canvas(self):
        if self.current_canvas_type != "puzzle":
            self.canvas_layout.removeWidget(self.current_canvas)
            self.current_canvas.hide()
            
            self.canvas_layout.addWidget(self.puzzle_canvas, 0, 0)
            self.puzzle_canvas.show()
            self.current_canvas = self.puzzle_canvas
            self.current_canvas_type = "puzzle"
            
            self.tools_group.setVisible(False)
            self.tree_tools_group.setVisible(False)
            self.puzzle_tools_group.setVisible(True)
            
            self.update_algo_combo_for_puzzle()
            
            self.status_label.setText("8-Puzzle Mode - Click tiles to move, use AI Solver for solution")

    def update_algo_combo_for_puzzle(self):
        self.algo_combo.clear()
        self.algo_combo.addItems(list(PUZZLE_ALGO_MAP.keys()))

    def solve_with_best_algorithm(self):
        if self.current_canvas_type == "tree":
            start = self.tree_canvas.get_start_node()
            goal = self.tree_canvas.get_goal_node()
            
            if not start or not goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal nodes first.")
                return
            
            analysis = self.analyze_tree_for_ai_agent()
            best_algo = analysis['suggested_algo']
            
            self.tree_canvas.set_algorithm(best_algo)
            self.tree_canvas.clear_marks()
            
            if best_algo == "BFS":
                gen_func = tree_bfs_generator
            elif best_algo == "DFS":
                gen_func = tree_dfs_generator
            elif best_algo == "UCS":
                gen_func = tree_ucs_generator
            elif best_algo == "Greedy":
                gen_func = tree_greedy_generator
            elif best_algo == "A*":
                gen_func = tree_astar_generator
            elif best_algo == "DLS":
                gen_func = tree_dls_generator
            elif best_algo == "IDS":
                gen_func = tree_ids_generator
            elif best_algo == "Hill Climbing":
                gen_func = tree_hill_climbing_generator
            elif best_algo == "Beam Search":
                gen_func = tree_beam_search_generator
            else:
                gen_func = tree_bfs_generator
            
            if best_algo in ["DLS", "IDS"]:
                gen = gen_func(self.tree_canvas.tree_structure, start, goal, 
                             10 if best_algo == "DLS" else 50, self.tree_canvas)
            elif best_algo == "Hill Climbing":
                gen = gen_func(self.tree_canvas.tree_structure, start, goal,
                             self.hill_climbing_iterations, self.tree_canvas)
            elif best_algo == "Beam Search":
                gen = gen_func(self.tree_canvas.tree_structure, start, goal,
                             self.beam_width, self.tree_canvas)
            else:
                gen = gen_func(self.tree_canvas.tree_structure, start, goal, self.tree_canvas)
            
            # Create visualization generator
            def visualize_generator():
                path = None
                for ev in gen:
                    kind, data = ev
                    if kind == "visit":
                        node = data
                        if node in self.tree_canvas.tree_structure['nodes']:
                            self.tree_canvas.tree_structure['nodes'][node]['visited'] = True
                        self.tree_canvas.update()
                        yield ("visualize", node)
                    elif kind == "expand":
                        node = data
                        if node in self.tree_canvas.tree_structure['nodes']:
                            self.tree_canvas.tree_structure['nodes'][node]['frontier'] = True
                        self.tree_canvas.update()
                        yield ("visualize", node)
                    elif kind == "path":
                        path = data
                        break
                    elif kind == "frontier":
                        node = data
                        if node in self.tree_canvas.tree_structure['nodes']:
                            self.tree_canvas.tree_structure['nodes'][node]['frontier'] = True
                        self.tree_canvas.update()
                        yield ("visualize", node)
                
                if path:
                    start_node = self.tree_canvas.get_start_node()
                    if start_node and start_node not in path:
                        path.insert(0, start_node)
                    
                    self.tree_canvas.highlight_path(path)
                    self.tree_canvas.update()
                    self.status_label.setText(f"AI Agent solved with {best_algo}! Path: {' → '.join(path)}")
                    yield ("path_found", path)
                else:
                    self.status_label.setText(f"AI Agent ({best_algo}): No path found")
                    yield ("no_path", None)
            
            # Start visualization
            viz_gen = visualize_generator()
            self.current_generator = viz_gen
            self.current_algorithm = f"AI Agent ({best_algo})"
            self.current_start_time = time.time()
            self.is_paused = False
            
            self.running = True
            self.timer.start(self.speed_slider.value())
            self.status_label.setText(f"AI Agent visualizing {best_algo}...")
        
        elif self.current_canvas_type == "puzzle":
            algorithm = self.algo_combo.currentText()
            if not algorithm:
                QMessageBox.warning(self, "Error", "Select an algorithm first")
                return
            
            self.status_label.setText(f"Solving 8-Puzzle with {algorithm}...")
            QApplication.processEvents()
            
            result = self.puzzle_canvas.solve_with_algorithm(algorithm, "manhattan")
            
            if result:
                self.puzzle_canvas.solution_path = result['solution']
                self.puzzle_canvas.current_step = 0
                
                self.status_label.setText(f"8-Puzzle solved in {result['time']:.2f}s with {result['steps']} steps.")
                
                # Start visualization
                def puzzle_viz_generator(solution):
                    for i, state in enumerate(solution):
                        self.puzzle_canvas.current_state = [row[:] for row in state]
                        self.puzzle_canvas.current_step = i
                        self.puzzle_canvas.update()
                        yield ("visualize", state)
                        if i == len(solution) - 1:
                            yield ("path_found", solution)
                            return
                    yield ("no_path", None)
                
                viz_gen = puzzle_viz_generator(result['solution'])
                self.current_generator = viz_gen
                self.current_algorithm = f"AI Agent ({algorithm})"
                self.current_start_time = time.time()
                self.is_paused = False
                
                self.running = True
                self.timer.start(self.speed_slider.value())
                self.status_label.setText(f"AI Agent visualizing {algorithm} solution...")
            else:
                self.status_label.setText("8-Puzzle: No solution found")
        
        else:
            if not self.grid_canvas.start or not self.grid_canvas.goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal first.")
                return
            
            analysis = analyze_map(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
            best_algo = analysis['suggestion']
            
            self.grid_canvas.clear_marks()
            grid_copy = [row[:] for row in self.grid_canvas.grid]
            
            if best_algo == "BFS":
                gen_func = bfs_generator
            elif best_algo == "DFS":
                gen_func = dfs_generator
            elif best_algo == "UCS":
                gen_func = ucs_generator
            elif best_algo == "Greedy":
                gen_func = greedy_generator
            elif best_algo == "A*":
                gen_func = astar_generator
            elif best_algo == "DLS":
                gen_func = dls_wrapper_generator
            elif best_algo == "IDS":
                gen_func = ids_wrapper_generator
            elif best_algo == "Hill Climbing":
                gen_func = hill_climbing_wrapper_generator
            elif best_algo == "Beam Search":
                gen_func = beam_search_wrapper_generator
            else:
                gen_func = bfs_generator
            
            if best_algo in ["DLS", "IDS", "Hill Climbing", "Beam Search"]:
                if best_algo == "DLS":
                    gen = gen_func(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, 10)
                elif best_algo == "IDS":
                    gen = gen_func(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, 50)
                elif best_algo == "Hill Climbing":
                    gen = gen_func(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, 1000)
                elif best_algo == "Beam Search":
                    gen = gen_func(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, 2)
            else:
                gen = gen_func(grid_copy, self.grid_canvas.start, self.grid_canvas.goal)
            
            # Create visualization generator
            def visualize_generator():
                path = None
                for ev in gen:
                    kind, data = ev
                    if kind == "visit":
                        r, c = data
                        if self.grid_canvas.grid[r][c] not in (5, 6):
                            self.grid_canvas.grid[r][c] = 2
                        self.grid_canvas.update()
                        yield ("visualize", data)
                    elif kind == "expand":
                        r, c = data
                        if self.grid_canvas.grid[r][c] not in (5, 6):
                            self.grid_canvas.grid[r][c] = 3
                        self.grid_canvas.update()
                        yield ("visualize", data)
                    elif kind == "path":
                        path = data
                        break
                    elif kind == "frontier":
                        r, c = data
                        if self.grid_canvas.grid[r][c] not in (5, 6):
                            self.grid_canvas.grid[r][c] = 4
                        self.grid_canvas.update()
                        yield ("visualize", data)
                
                if path:
                    for (r, c) in path:
                        if self.grid_canvas.grid[r][c] not in (5, 6):
                            self.grid_canvas.grid[r][c] = 4
                    self.grid_canvas.update()
                    
                    self.status_label.setText(f"AI Agent solved with {best_algo}! Path length: {len(path)-1}")
                    yield ("path_found", path)
                else:
                    self.status_label.setText(f"AI Agent ({best_algo}): No path found")
                    yield ("no_path", None)
            
            # Start visualization
            viz_gen = visualize_generator()
            self.current_generator = viz_gen
            self.current_algorithm = f"AI Agent ({best_algo})"
            self.current_start_time = time.time()
            self.is_paused = False
            
            self.running = True
            self.timer.start(self.speed_slider.value())
            self.status_label.setText(f"AI Agent visualizing {best_algo}...")

    def switch_to_tree_canvas(self):
        if self.current_canvas_type != "tree":
            self.canvas_layout.removeWidget(self.current_canvas)
            self.current_canvas.hide()
            
            self.canvas_layout.addWidget(self.tree_canvas, 0, 0)
            self.tree_canvas.show()
            self.current_canvas = self.tree_canvas
            self.current_canvas_type = "tree"
            
            self.tools_group.setVisible(False)
            self.tree_tools_group.setVisible(True)
            self.puzzle_tools_group.setVisible(False)
            
            self.update_algo_combo_for_tree()
            
            self.set_tree_mode("start")
            self.status_label.setText("Tree View Mode - Click nodes to set Start/Goal or add/remove nodes/edges")

    def switch_to_grid_canvas(self):
        if self.current_canvas_type != "grid":
            self.canvas_layout.removeWidget(self.current_canvas)
            self.current_canvas.hide()
            
            self.canvas_layout.addWidget(self.grid_canvas, 0, 0)
            self.grid_canvas.show()
            self.current_canvas = self.grid_canvas
            self.current_canvas_type = "grid"
            
            self.tools_group.setVisible(True)
            self.tree_tools_group.setVisible(False)
            self.puzzle_tools_group.setVisible(False)
            
            self.update_algo_combo_for_grid()
            self.status_label.setText("Grid View Mode - Set start and goal points")

    def update_algo_combo_for_tree(self):
        self.algo_combo.clear()
        self.algo_combo.addItems(list(TREE_ALGO_MAP.keys()))

    def update_algo_combo_for_grid(self):
        self.algo_combo.clear()
        self.algo_combo.addItems(list(GRID_ALGO_MAP.keys()))

    def set_tree_mode(self, mode):
        if self.current_canvas_type != "tree":
            return
        
        self.tree_canvas.set_mode(mode)
        
        tree_buttons = {
            "start": self.btn_tree_start,
            "goal": self.btn_tree_goal,
            "add_node": self.btn_tree_add_node,
            "remove_node": self.btn_tree_remove_node,
            "add_edge": self.btn_tree_add_edge
        }
        
        for btn_mode, btn in tree_buttons.items():
            btn.setChecked(btn_mode == mode)
            
        self.status_label.setText(f"Tree Mode: {mode}")

    def set_mode_all(self, mode):
        if self.current_canvas_type != "grid":
            self.status_label.setText(f"Grid mode only. Current: {self.current_canvas_type}")
            return
        
        self.grid_canvas.set_mode(mode)
        
        tools_buttons = {
            "start": self.btn_start_point,
            "goal": self.btn_goal_point,
            "wall": self.btn_wall,
            "drag": self.btn_drag,
            "delete": self.btn_delete
        }
        
        for btn_mode, btn in tools_buttons.items():
            btn.setChecked(btn_mode == mode)
            
        self.status_label.setText(f"Grid Mode: {mode}")

    def reset_tree(self):
        if self.current_canvas_type == "tree":
            self.tree_canvas.reset_all()
            self.status_label.setText("Tree reset to default structure")
            self.set_tree_mode("start")

    def delete_all(self):
        if self.current_canvas_type == "tree":
            self.status_label.setText("Use 'Reset Tree' button for tree")
            return
        elif self.current_canvas_type == "puzzle":
            self.status_label.setText("Use 'Reset' button for puzzle")
            return
        
        reply = QMessageBox.question(
            self, "Delete All",
            "Are you sure you want to delete everything?\n\nThis will remove all walls, start, goal, and marks.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.grid_canvas.delete_all()
            self.status_label.setText("Everything deleted - Canvas is now clean")
            self.stats_label.setText("Stats: -")
        else:
            self.status_label.setText("Delete cancelled")

    def add_problem_from_file(self):
        filepath, _ = QFileDialog.getOpenFileName(
            self, 
            "Open Problem File",
            "",
            "All Files (*.*);;Text Files (*.txt);;JSON Files (*.json);;Python Files (*.py)"
        )
        
        if not filepath:
            return
        
        file_ext = os.path.splitext(filepath)[1].lower()
        
        if file_ext == '.json':
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                if data.get('type') == 'tree' or 'tree' in data:
                    if self.current_canvas_type != "tree":
                        self.switch_to_tree_canvas()
                    
                    success, message = self.tree_canvas.load_tree_from_file(filepath)
                    if success:
                        self.status_label.setText(f"Tree loaded: {os.path.basename(filepath)}")
                        self.set_tree_mode("start")
                        
                        # Enable AI Agent after loading
                        self.btn_ai_agent.setEnabled(True)
                        
                    else:
                        QMessageBox.warning(self, "Error", 
                                          f"Failed to load tree file:\n{message}")
                    return
                
                elif 'cells' in data or 'grid' in data or 'maze' in data:
                    if self.current_canvas_type != "grid":
                        self.switch_to_grid_canvas()
                    
                    success = self.grid_canvas.load_problem_from_file(filepath)
                    if success:
                        self.status_label.setText(f"Grid/Maze loaded: {os.path.basename(filepath)}")
                        if self.grid_canvas.start and self.grid_canvas.goal:
                            info = analyze_map(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                            self.stats_label.setText(
                                f"Wall%:{info['wall_ratio'] * 100:.1f} Dist:{info['distance']} Branch:{info['branching']:.2f}")
                        
                        # Enable AI Agent after loading
                        self.btn_ai_agent.setEnabled(True)
                        
                    else:
                        QMessageBox.warning(self, "Error", 
                                          f"Failed to load grid file:\n{os.path.basename(filepath)}")
                    return
                
                elif data.get('type') == 'puzzle' or 'puzzle' in data:
                    if self.current_canvas_type != "puzzle":
                        self.switch_to_puzzle_canvas()
                    
                    try:
                        start_state = data.get('start_state', self.puzzle_canvas.start_state)
                        goal_state = data.get('goal_state', self.puzzle_canvas.goal_state)
                        
                        self.puzzle_canvas.set_start_state(start_state)
                        self.puzzle_canvas.set_goal_state(goal_state)
                        self.puzzle_canvas.reset_to_start()
                        
                        self.status_label.setText(f"8-Puzzle loaded: {os.path.basename(filepath)}")
                        
                        # Enable AI Agent after loading
                        self.btn_ai_agent.setEnabled(True)
                        
                    except:
                        QMessageBox.warning(self, "Error", "Failed to load 8-Puzzle file")
                    return
                
            except json.JSONDecodeError:
                pass
        
        if self.current_canvas_type == "tree":
            if self.try_load_tree_text(filepath):
                # Enable AI Agent after loading
                self.btn_ai_agent.setEnabled(True)
                return
            else:
                QMessageBox.warning(self, "Error",
                                  f"File is not in a recognized tree format.\n\n" +
                                  f"For tree files, use JSON format with:\n" +
                                  f"- 'type': 'tree'\n" +
                                  f"- 'nodes': object with node data\n" +
                                  f"- 'edges': array of edge tuples")
        elif self.current_canvas_type == "puzzle":
            QMessageBox.warning(self, "Error", 
                              "For 8-Puzzle files, use JSON format with:\n" +
                              "- 'type': 'puzzle'\n" +
                              "- 'start_state': 3x3 array\n" +
                              "- 'goal_state': 3x3 array")
        else:
            success = self.grid_canvas.load_problem_from_file(filepath)
            if success:
                self.status_label.setText(f"Problem loaded: {os.path.basename(filepath)}")
                if self.grid_canvas.start and self.grid_canvas.goal:
                    info = analyze_map(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                    self.stats_label.setText(
                        f"Wall%:{info['wall_ratio'] * 100:.1f} Dist:{info['distance']} Branch:{info['branching']:.2f}")
                
                # Enable AI Agent after loading
                self.btn_ai_agent.setEnabled(True)
                
            else:
                QMessageBox.warning(self, "Error", 
                                  f"Failed to load problem from file.\n\n" +
                                  f"Supported formats:\n" +
                                  f"1. JSON format with 'cells', 'start', 'goal' keys\n" +
                                  f"2. Text format:\n" +
                                  f"   - 'S' or 's' for start\n" +
                                  f"   - 'G' or 'g' for goal\n" +
                                  f"   - '#' or '1' or 'X' for walls\n" +
                                  f"   - '.' or '0' or space for empty cells")

    def try_load_tree_text(self, filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            
            lines = content.split('\n')
            if not lines:
                return False
            
            nodes_section = False
            edges_section = False
            
            tree_data = {
                'nodes': {},
                'edges': []
            }
            
            for line in lines:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                if line.lower() == '[nodes]':
                    nodes_section = True
                    edges_section = False
                    continue
                elif line.lower() == '[edges]':
                    edges_section = True
                    nodes_section = False
                    continue
                
                if nodes_section:
                    parts = line.split(':')
                    if len(parts) >= 2:
                        node_id = parts[0].strip()
                        label = parts[1].strip() if len(parts) > 1 else node_id
                        is_start = parts[2].lower() == 'true' if len(parts) > 2 else False
                        is_goal = parts[3].lower() == 'true' if len(parts) > 3 else False
                        
                        tree_data['nodes'][node_id] = {
                            'label': label,
                            'level': 0,
                            'is_start': is_start,
                            'is_goal': is_goal,
                            'children': []
                        }
                
                elif edges_section:
                    if '->' in line:
                        parts = line.split('->')
                    elif ',' in line:
                        parts = line.split(',')
                    else:
                        parts = line.split()
                    
                    if len(parts) >= 2:
                        parent = parts[0].strip()
                        child = parts[1].strip()
                        tree_data['edges'].append((parent, child, 1))
            
            if tree_data['nodes']:
                if self.current_canvas_type != "tree":
                    self.switch_to_tree_canvas()
                
                self.tree_canvas.tree_structure = {
                    'nodes': tree_data['nodes'],
                    'edges': tree_data['edges']
                }
                
                for parent, child, cost in tree_data['edges']:
                    if parent in self.tree_canvas.tree_structure['nodes'] and child in self.tree_canvas.tree_structure['nodes'][parent]['children']:
                        continue
                    if parent in self.tree_canvas.tree_structure['nodes']:
                        self.tree_canvas.tree_structure['nodes'][parent]['children'].append(child)
                
                self.tree_canvas.calculate_levels()
                self.tree_canvas.calculate_node_positions()
                self.tree_canvas.update()
                self.tree_canvas.start_goal_changed.emit()
                
                self.status_label.setText(f"Tree loaded from text: {len(tree_data['nodes'])} nodes, {len(tree_data['edges'])} edges")
                self.set_tree_mode("start")
                
                return True
            
            QMessageBox.warning(self, "Error",
                              "Tree text file format not recognized.\n\n" +
                              "Expected format:\n" +
                              "[nodes]\n" +
                              "A:LabelA:true:false\n" +
                              "B:LabelB:false:true\n" +
                              "[edges]\n" +
                              "A->B\n" +
                              "A->C\n\n" +
                              "Or use JSON format with 'type': 'tree'")
            return False
            
        except Exception as e:
            print(f"Error loading tree text: {e}")
            return False

    def on_view_mode_selected(self, mode):
        self.current_view_label.setText(f"Current: {mode}")
        
        if mode == "Tree":
            self.switch_to_tree_canvas()
        elif mode == "8-Puzzle":
            self.switch_to_puzzle_canvas()
        else:
            self.switch_to_grid_canvas()
            self.grid_canvas.set_view_mode(mode)
        
        self.status_label.setText(f"View mode changed to: {mode}")

    def on_start_goal_changed(self):
        if self.current_canvas_type == "tree":
            start = self.tree_canvas.get_start_node()
            goal = self.tree_canvas.get_goal_node()
            
            if start and goal:
                self.status_label.setText(f"Tree: Start={start}, Goal={goal}")
                
                total_nodes = len(self.tree_canvas.tree_structure['nodes'])
                total_edges = len(self.tree_canvas.tree_structure['edges'])
                levels_count = len(self.tree_canvas.tree_structure.get('levels', {}))
                self.stats_label.setText(f"Nodes: {total_nodes} | Edges: {total_edges} | Levels: {levels_count}")
                
                # Enable AI Agent when both start and goal are set
                self.btn_ai_agent.setEnabled(True)
            else:
                if start and not goal:
                    self.status_label.setText("Tree: Set Goal node")
                elif not start and goal:
                    self.status_label.setText("Tree: Set Start node")
                else:
                    self.status_label.setText("Tree: Set Start and Goal nodes")
                self.stats_label.setText("Stats: -")
                
                # Disable AI Agent if start or goal is missing
                self.btn_ai_agent.setEnabled(False)
        
        elif self.current_canvas_type == "puzzle":
            current_state = self.puzzle_canvas.get_state()
            manhattan = self.puzzle_canvas.manhattan_distance(current_state)
            misplaced = self.puzzle_canvas.misplaced_tiles(current_state)
            solvable = self.puzzle_canvas.is_solvable(current_state)
            
            self.status_label.setText(f"8-Puzzle: Manhattan={manhattan}, Misplaced={misplaced}")
            self.stats_label.setText(f"Solvable: {'Yes' if solvable else 'No'} | Step: {self.puzzle_canvas.current_step}")
            
            # Enable AI Agent for puzzle
            self.btn_ai_agent.setEnabled(True)
        
        else:
            if self.grid_canvas.start and self.grid_canvas.goal:
                self.status_label.setText("Start and Goal set. Click 'AI Adviser' for analysis.")
                info = analyze_map(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                self.stats_label.setText(
                    f"Wall%:{info['wall_ratio'] * 100:.1f} Dist:{info['distance']} Branch:{info['branching']:.2f}")
                
                # Enable AI Agent when both start and goal are set
                self.btn_ai_agent.setEnabled(True)
            else:
                if self.grid_canvas.start and not self.grid_canvas.goal:
                    self.status_label.setText("Set Goal point")
                elif not self.grid_canvas.start and self.grid_canvas.goal:
                    self.status_label.setText("Set Start point")
                else:
                    self.status_label.setText("Set Start and Goal points")
                self.stats_label.setText("Stats: -")
                
                # Disable AI Agent if start or goal is missing
                self.btn_ai_agent.setEnabled(False)

    def show_ai_advice(self):
        if self.current_canvas_type == "tree":
            start = self.tree_canvas.get_start_node()
            goal = self.tree_canvas.get_goal_node()
            
            if not start or not goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal nodes first.")
                return
            
            dialog = AIAgentDialog(self.tree_canvas.tree_structure, start, goal, self)
            dialog.exec_()
            return
        
        elif self.current_canvas_type == "puzzle":
            current_state = self.puzzle_canvas.get_state()
            manhattan = self.puzzle_canvas.manhattan_distance(current_state)
            misplaced = self.puzzle_canvas.misplaced_tiles(current_state)
            solvable = self.puzzle_canvas.is_solvable(current_state)
            
            advice = f"""
            8-Puzzle AI Adviser:
            
            Current State Analysis:
            • Manhattan Distance: {manhattan}
            • Misplaced Tiles: {misplaced}
            • Solvable: {'Yes' if solvable else 'No'}
            
            Recommendations:
            """
            
            if manhattan <= 5:
                advice += "• BFS or DFS for quick solution\n"
            elif misplaced <= 3:
                advice += "• Greedy search effective\n"
            else:
                advice += "• A* with Manhattan heuristic (optimal)\n"
            
            if not solvable:
                advice += "\n⚠️ State is unsolvable! Shuffle again."
            
            QMessageBox.information(self, "8-Puzzle AI Adviser", advice)
            return
        
        if not self.grid_canvas.start or not self.grid_canvas.goal:
            QMessageBox.warning(self, "Error", "Set Start and Goal first.")
            return
        
        self.status_label.setText("AI Adviser: analyzing map...")
        info = analyze_map(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
        self.status_label.setText(f"AI Suggests: {info['suggestion']}")
        self.stats_label.setText(
            f"Wall%:{info['wall_ratio'] * 100:.1f} Dist:{info['distance']} Branch:{info['branching']:.2f}")

        extra_info = ""
        if info['ids_recommended']:
            extra_info = "\n\nNote: Consider using IDS for large search spaces (memory efficient)."
        elif info['distance'] is not None and info['distance'] > 10:
            extra_info = "\n\nTip: For deep searches, try DLS or IDS to control search depth."

        QMessageBox.information(self, "AI Adviser",
                              f"Suggested Algorithm: {info['suggestion']}\n\nReasons:\n- " +
                              "\n- ".join(info['reasons']) + extra_info)

    def analyze_tree_for_ai_agent(self):
        start = self.tree_canvas.get_start_node()
        goal = self.tree_canvas.get_goal_node()
        tree_structure = self.tree_canvas.tree_structure
        
        total_nodes = len(tree_structure['nodes'])
        total_edges = len(tree_structure['edges'])
        levels = len(tree_structure.get('levels', {}))
        
        branching_sum = 0
        for node in tree_structure['nodes'].values():
            branching_sum += len(node['children'])
        branching_factor = branching_sum / total_nodes if total_nodes > 0 else 0
        
        reasons = []
        suggested_algo = "BFS"
        
        if total_nodes > 20:
            reasons.append("Large tree - BFS guarantees shortest path")
            suggested_algo = "BFS"
        elif total_nodes < 10:
            reasons.append("Small tree - DFS is efficient for exploration")
            suggested_algo = "DFS"
        
        if branching_factor > 2.5:
            reasons.append(f"High branching factor ({branching_factor:.2f}) - UCS handles edge costs")
            suggested_algo = "UCS"
        
        if not start or not goal:
            suggested_algo = "BFS"
            reasons.append("Start and goal required - using default BFS")
        else:
            start_level = tree_structure['nodes'][start]['level'] if start in tree_structure['nodes'] else 0
            goal_level = tree_structure['nodes'][goal]['level'] if goal in tree_structure['nodes'] else 0
            level_diff = abs(start_level - goal_level)
            
            if level_diff > 3:
                reasons.append(f"Large level difference ({level_diff}) - A* with heuristic efficient")
                suggested_algo = "A*"
            elif any(edge[2] > 1 for edge in tree_structure['edges']):
                reasons.append("Variable edge costs - UCS handles costs optimally")
                suggested_algo = "UCS"
        
        if branching_factor > 3.0 and total_nodes > 15:
            reasons.append(f"Very high branching factor ({branching_factor:.2f}) - Beam Search may be more efficient")
            suggested_algo = "Beam Search"
        
        max_level_size = 0
        for level_nodes in tree_structure.get('levels', {}).values():
            if len(level_nodes) > max_level_size:
                max_level_size = len(level_nodes)
        
        if max_level_size > 5 and branching_factor > 2.0:
            reasons.append(f"Wide tree structure (max {max_level_size} nodes per level) - Hill Climbing may find solution faster")
            suggested_algo = "Hill Climbing"
        
        return {
            'suggested_algo': suggested_algo,
            'reasons': reasons,
            'total_nodes': total_nodes,
            'total_edges': total_edges,
            'levels': levels,
            'branching_factor': branching_factor
        }

    def do_split_selection(self):
        dialog = AlgoSelectDialog(self)
        if dialog.exec_():
            selected = dialog.selected()
            if selected:
                self.enter_split_mode(selected)

    def enter_split_mode(self, algorithms):
        if len(algorithms) == 0:
            QMessageBox.warning(self, "Error", "Select at least one algorithm")
            return
        
        self.is_split_mode = True
        self.split_algorithms = algorithms
        
        self.current_canvas.hide()
        
        self.splitter = QSplitter(Qt.Horizontal)
        self.splitter.setChildrenCollapsible(False)
        self.splitter.setHandleWidth(4)
        self.splitter.setStyleSheet("""
            QSplitter::handle {
                background-color: #cccccc;
                border: 1px solid #999999;
                width: 4px;
            }
            QSplitter::handle:hover {
                background-color: #aaaaaa;
            }
        """)
        
        self.original_canvas_type = self.current_canvas_type
        self.original_canvas = self.current_canvas
        
        if self.current_canvas_type == "grid":
            original_data = {
                'grid': [row[:] for row in self.grid_canvas.grid],
                'start': self.grid_canvas.start,
                'goal': self.grid_canvas.goal,
                'view_mode': self.grid_canvas.view_mode
            }
        elif self.current_canvas_type == "tree":
            original_data = {
                'tree_structure': {
                    'nodes': copy.deepcopy(self.tree_canvas.tree_structure['nodes']),
                    'edges': self.tree_canvas.tree_structure['edges'][:]
                },
                'node_positions': copy.deepcopy(self.tree_canvas.node_positions),
                'start': self.tree_canvas.get_start_node(),
                'goal': self.tree_canvas.get_goal_node()
            }
        elif self.current_canvas_type == "puzzle":
            original_data = {
                'start_state': [row[:] for row in self.puzzle_canvas.start_state],
                'goal_state': [row[:] for row in self.puzzle_canvas.goal_state],
                'current_state': [row[:] for row in self.puzzle_canvas.current_state]
            }
        
        self.split_panels = []
        self.split_generators = {}
        
        available_width = self.canvas_container.width()
        panel_count = len(algorithms)
        handle_width = 4 * (panel_count - 1)
        panel_width = max(400, (available_width - handle_width) // panel_count)
        
        for i, algo_name in enumerate(algorithms):
            container = QWidget()
            container.setMinimumSize(panel_width, 600)
            container.setMaximumWidth(panel_width)
            container_layout = QVBoxLayout(container)
            container_layout.setContentsMargins(4, 4, 4, 4)
            container_layout.setSpacing(4)
            
            title_label = QLabel(f"🏁 {algo_name}")
            title_label.setAlignment(Qt.AlignCenter)
            title_label.setStyleSheet("""
                QLabel {
                    color: #2c3e50;
                    font-weight: bold;
                    font-size: 14px;
                    padding: 8px;
                    background-color: #e9ecef;
                    border: 2px solid #6c757d;
                    border-radius: 6px;
                    text-align: center;
                }
            """)
            container_layout.addWidget(title_label)
            
            if self.current_canvas_type == "grid":
                cell_size = max(15, (panel_width - 60) // 30)
                canvas = Canvas(rows=30, cols=30, cell=cell_size, view_mode=original_data['view_mode'])
                canvas.grid = [row[:] for row in original_data['grid']]
                canvas.start = original_data['start']
                canvas.goal = original_data['goal']
                canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                canvas.update()
            elif self.current_canvas_type == "tree":
                canvas = TreeCanvas()
                canvas.tree_structure = original_data['tree_structure']
                canvas.node_positions = copy.deepcopy(original_data['node_positions'])
                if original_data['start']:
                    canvas.tree_structure['nodes'][original_data['start']]['is_start'] = True
                if original_data['goal']:
                    canvas.tree_structure['nodes'][original_data['goal']]['is_goal'] = True
                canvas.calculate_levels()
                canvas.setMinimumSize(panel_width - 20, 500)
                canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                canvas.in_split_mode = True
                canvas.update()
            elif self.current_canvas_type == "puzzle":
                canvas = PuzzleCanvas()
                canvas.start_state = [row[:] for row in original_data['start_state']]
                canvas.goal_state = [row[:] for row in original_data['goal_state']]
                canvas.current_state = [row[:] for row in original_data['current_state']]
                canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                canvas.update()
            
            container_layout.addWidget(canvas, 1)
            
            stats_label = QLabel("⏱️ Ready")
            stats_label.setAlignment(Qt.AlignCenter)
            stats_label.setStyleSheet("""
                QLabel {
                    color: #6c757d;
                    font-size: 12px;
                    font-weight: bold;
                    padding: 8px;
                    background-color: #f8f9fa;
                    border: 1px solid #dee2e6;
                    border-radius: 4px;
                    text-align: center;
                }
            """)
            
            container_layout.addWidget(stats_label)
            
            self.splitter.addWidget(container)
            self.split_panels.append({
                'container': container,
                'canvas': canvas,
                'stats_label': stats_label,
                'algo_name': algo_name,
                'is_finished': False
            })
        
        self.canvas_layout.removeWidget(self.current_canvas)
        self.canvas_layout.addWidget(self.splitter, 0, 0)
        
        self.tools_group.setVisible(False)
        self.tree_tools_group.setVisible(False)
        self.puzzle_tools_group.setVisible(False)
        
        self.create_split_control_panel()
        
        self.status_label.setText(f"Split mode active: {len(algorithms)} algorithms ready. Click 'Start All' to begin.")
        self.stats_label.setText(f"Algorithms: {', '.join(algorithms)}")

    def create_split_control_panel(self):
        control_panel = QWidget()
        control_layout = QHBoxLayout(control_panel)
        control_layout.setContentsMargins(8, 8, 8, 8)
        control_layout.setSpacing(12)
        
        self.btn_split_start_all = QPushButton("▶ Start All")
        self.btn_split_start_all.setMinimumHeight(40)
        self.btn_split_start_all.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
                border-radius: 6px;
                border: 2px solid #218838;
            }
            QPushButton:hover {
                background-color: #218838;
                border: 2px solid #1e7e34;
            }
            QPushButton:disabled {
                background-color: #6c757d;
                border: 2px solid #5a6268;
            }
        """)
        self.btn_split_start_all.clicked.connect(self.start_all_algorithms)
        
        self.btn_split_pause_all = QPushButton("⏸️ Pause All")
        self.btn_split_pause_all.setMinimumHeight(40)
        self.btn_split_pause_all.setStyleSheet("""
            QPushButton {
                background-color: #ffc107;
                color: #212529;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
                border-radius: 6px;
                border: 2px solid #e0a800;
            }
            QPushButton:hover {
                background-color: #e0a800;
                border: 2px solid #d39e00;
            }
            QPushButton:disabled {
                background-color: #6c757d;
                border: 2px solid #5a6268;
            }
        """)
        self.btn_split_pause_all.clicked.connect(self.pause_all_algorithms)
        self.btn_split_pause_all.setEnabled(False)
        
        self.btn_split_reset_all = QPushButton("🔄 Reset All")
        self.btn_split_reset_all.setMinimumHeight(40)
        self.btn_split_reset_all.setStyleSheet("""
            QPushButton {
                background-color: #17a2b8;
                color: white;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
                border-radius: 6px;
                border: 2px solid #138496;
            }
            QPushButton:hover {
                background-color: #138496;
                border: 2px solid #117a8b;
            }
        """)
        self.btn_split_reset_all.clicked.connect(self.reset_all_algorithms)
        
        self.btn_split_exit = QPushButton("❌ Exit Split Mode")
        self.btn_split_exit.setMinimumHeight(40)
        self.btn_split_exit.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
                border-radius: 6px;
                border: 2px solid #c82333;
            }
            QPushButton:hover {
                background-color: #c82333;
                border: 2px solid #bd2130;
            }
        """)
        self.btn_split_exit.clicked.connect(self.exit_split_mode)
        
        control_layout.addWidget(self.btn_split_start_all)
        control_layout.addWidget(self.btn_split_pause_all)
        control_layout.addWidget(self.btn_split_reset_all)
        control_layout.addWidget(self.btn_split_exit)
        control_layout.addStretch()
        
        self.canvas_layout.addWidget(control_panel, 1, 0)
        self.split_control_widget = control_panel

    def start_all_algorithms(self):
        if not self.is_split_mode:
            return
        
        self.split_generators.clear()
        
        if not self.timer.isActive():
            self.timer.start(self.speed_slider.value())
        
        for i, panel_data in enumerate(self.split_panels):
            if panel_data['is_finished']:
                continue
                
            algo_name = panel_data['algo_name']
            canvas = panel_data['canvas']
            stats_label = panel_data['stats_label']
            
            if hasattr(canvas, 'clear_marks'):
                canvas.clear_marks()
            
            if isinstance(canvas, Canvas):
                if not canvas.start or not canvas.goal:
                    stats_label.setText("❌ Set Start and Goal first")
                    continue
                
                grid_copy = [row[:] for row in canvas.grid]
                
                if algo_name in GRID_ALGO_MAP:
                    gen_func = GRID_ALGO_MAP[algo_name]
                else:
                    gen_func = bfs_generator
                
                if algo_name == "DLS":
                    gen = gen_func(grid_copy, canvas.start, canvas.goal, self.dls_limit)
                elif algo_name == "IDS":
                    gen = gen_func(grid_copy, canvas.start, canvas.goal, self.ids_max_depth)
                elif algo_name == "Hill Climbing":
                    gen = gen_func(grid_copy, canvas.start, canvas.goal, self.hill_climbing_iterations)
                elif algo_name == "Beam Search":
                    gen = gen_func(grid_copy, canvas.start, canvas.goal, self.beam_width)
                else:
                    gen = gen_func(grid_copy, canvas.start, canvas.goal)
                
                self.split_generators[i] = {
                    'gen': gen,
                    'canvas': canvas,
                    'stats_label': stats_label,
                    'algo_name': algo_name,
                    'type': 'grid',
                    'start_time': time.time(),
                    'nodes': 0,
                    'steps': 0
                }
                
            elif isinstance(canvas, TreeCanvas):
                start = canvas.get_start_node()
                goal = canvas.get_goal_node()
                
                if not start or not goal:
                    stats_label.setText("❌ Set Start and Goal nodes")
                    continue
                
                canvas.set_algorithm(algo_name)
                canvas.clear_marks()
                
                if algo_name in TREE_ALGO_MAP:
                    gen_func = TREE_ALGO_MAP[algo_name]
                else:
                    gen_func = tree_bfs_generator
                
                if algo_name == "DLS":
                    gen = gen_func(canvas.tree_structure, start, goal, self.dls_limit, canvas)
                elif algo_name == "IDS":
                    gen = gen_func(canvas.tree_structure, start, goal, self.ids_max_depth, canvas)
                elif algo_name == "Hill Climbing":
                    gen = gen_func(canvas.tree_structure, start, goal, self.hill_climbing_iterations, canvas)
                elif algo_name == "Beam Search":
                    gen = gen_func(canvas.tree_structure, start, goal, self.beam_width, canvas)
                else:
                    gen = gen_func(canvas.tree_structure, start, goal, canvas)
                
                self.split_generators[i] = {
                    'gen': gen,
                    'canvas': canvas,
                    'stats_label': stats_label,
                    'algo_name': algo_name,
                    'type': 'tree',
                    'start_time': time.time(),
                    'nodes': 0,
                    'steps': 0
                }
                
            elif isinstance(canvas, PuzzleCanvas):
                result = canvas.solve_with_algorithm(algo_name, "manhattan")
                
                if result:
                    def puzzle_step_generator(solution):
                        for i, state in enumerate(solution):
                            yield ("step", (state, i))
                            if i == len(solution) - 1:
                                yield ("path", solution)
                                return
                        yield ("not_found", None)
                    
                    gen = puzzle_step_generator(result['solution'])
                    canvas.solution_path = result['solution']
                    canvas.current_step = 0
                    
                    self.split_generators[i] = {
                        'gen': gen,
                        'canvas': canvas,
                        'stats_label': stats_label,
                        'algo_name': algo_name,
                        'type': 'puzzle',
                        'start_time': time.time(),
                        'steps': 0,
                        'solution': result['solution']
                    }
                else:
                    stats_label.setText("❌ No solution found")
                    panel_data['is_finished'] = True
                    continue
            
            stats_label.setText(f"▶ Running {algo_name}...")
            canvas.update()
        
        self.btn_split_start_all.setEnabled(False)
        self.btn_split_pause_all.setEnabled(True)
        self.status_label.setText(f"Running {len(self.split_generators)} algorithms...")

    def pause_all_algorithms(self):
        if self.timer.isActive():
            self.timer.stop()
            self.btn_split_pause_all.setText("▶ Resume All")
            self.status_label.setText("Algorithms paused")
        else:
            self.timer.start(self.speed_slider.value())
            self.btn_split_pause_all.setText("⏸️ Pause All")
            self.status_label.setText("Algorithms resumed")

    def reset_all_algorithms(self):
        self.timer.stop()
        
        self.split_generators.clear()
        
        for i, panel_data in enumerate(self.split_panels):
            panel_data['is_finished'] = False
            canvas = panel_data['canvas']
            stats_label = panel_data['stats_label']
            
            if isinstance(canvas, Canvas):
                canvas.clear_marks()
                if canvas.start:
                    canvas.grid[canvas.start[0]][canvas.start[1]] = 5
                if canvas.goal:
                    canvas.grid[canvas.goal[0]][canvas.goal[1]] = 6
            elif isinstance(canvas, TreeCanvas):
                canvas.clear_marks()
                canvas.clear_costs()
            elif isinstance(canvas, PuzzleCanvas):
                canvas.reset_to_start()
            
            stats_label.setText("⏱️ Ready")
            canvas.update()
        
        self.btn_split_start_all.setEnabled(True)
        self.btn_split_pause_all.setText("⏸️ Pause All")
        self.btn_split_pause_all.setEnabled(False)
        
        self.status_label.setText("All algorithms reset")

    def exit_split_mode(self):
        if not self.is_split_mode:
            return
        
        self.timer.stop()
        self.running = False
        
        for panel_data in self.split_panels:
            if 'canvas' in panel_data:
                canvas = panel_data['canvas']
                canvas.deleteLater()
            if 'container' in panel_data:
                container = panel_data['container']
                container.deleteLater()
        
        self.split_generators.clear()
        self.split_panels = []
        self.split_algorithms = []
        
        if hasattr(self, 'splitter') and self.splitter:
            self.canvas_layout.removeWidget(self.splitter)
            self.splitter.deleteLater()
            self.splitter = None
        
        if self.split_control_widget:
            self.canvas_layout.removeWidget(self.split_control_widget)
            self.split_control_widget.deleteLater()
            self.split_control_widget = None
        
        self.current_canvas.show()
        self.canvas_layout.addWidget(self.current_canvas, 0, 0)
        
        if self.original_canvas_type == "tree":
            self.tree_tools_group.setVisible(True)
        elif self.original_canvas_type == "puzzle":
            self.puzzle_tools_group.setVisible(True)
        else:
            self.tools_group.setVisible(True)
        
        self.is_split_mode = False
        self.status_label.setText("Exited split mode")

    def start_animate_current(self):
        if self.is_split_mode:
            self.start_all_algorithms()
            return
            
        algorithm = self.algo_combo.currentText()
        
        if not algorithm:
            QMessageBox.warning(self, "Error", "Select an algorithm first")
            return
        
        if self.current_canvas_type == "grid":
            if not self.grid_canvas.start or not self.grid_canvas.goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal first.")
                return
            
            self.grid_canvas.clear_marks()
            grid_copy = [row[:] for row in self.grid_canvas.grid]
            
            if algorithm in ["DLS", "IDS", "Hill Climbing", "Beam Search"]:
                dialog = DLSSettingsDialog(self, algorithm, 
                                          self.dls_limit if algorithm == "DLS" else 
                                          self.ids_max_depth if algorithm == "IDS" else
                                          self.hill_climbing_iterations if algorithm == "Hill Climbing" else
                                          self.beam_width)
                if dialog.exec_():
                    settings = dialog.get_settings()
                    if algorithm == "DLS":
                        self.dls_limit = settings['limit']
                        gen = dls_wrapper_generator(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, self.dls_limit)
                    elif algorithm == "IDS":
                        self.ids_max_depth = settings['max_depth']
                        gen = ids_wrapper_generator(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, self.ids_max_depth)
                    elif algorithm == "Hill Climbing":
                        self.hill_climbing_iterations = settings['max_iterations']
                        gen = hill_climbing_wrapper_generator(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, self.hill_climbing_iterations)
                    elif algorithm == "Beam Search":
                        self.beam_width = settings['beam_width']
                        gen = beam_search_wrapper_generator(grid_copy, self.grid_canvas.start, self.grid_canvas.goal, self.beam_width)
                else:
                    return
            else:
                if algorithm not in GRID_ALGO_MAP:
                    QMessageBox.warning(self, "Error", f"Algorithm {algorithm} not supported for grid")
                    return
                gen_func = GRID_ALGO_MAP[algorithm]
                gen = gen_func(grid_copy, self.grid_canvas.start, self.grid_canvas.goal)
            
            self.current_generator = gen
            self.current_algorithm = algorithm
            self.current_start_time = time.time()
            self.is_paused = False
            
            self.running = True
            self.timer.start(self.speed_slider.value())
            self.status_label.setText(f"Running {algorithm}...")
            
        elif self.current_canvas_type == "tree":
            start = self.tree_canvas.get_start_node()
            goal = self.tree_canvas.get_goal_node()
            
            if not start or not goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal nodes first.")
                return
            
            self.tree_canvas.set_algorithm(algorithm)
            self.tree_canvas.clear_marks()
            
            if algorithm in ["DLS", "IDS", "Hill Climbing", "Beam Search"]:
                dialog = DLSSettingsDialog(self, algorithm, 
                                          self.dls_limit if algorithm == "DLS" else 
                                          self.ids_max_depth if algorithm == "IDS" else
                                          self.hill_climbing_iterations if algorithm == "Hill Climbing" else
                                          self.beam_width)
                if dialog.exec_():
                    settings = dialog.get_settings()
                    if algorithm == "DLS":
                        self.dls_limit = settings['limit']
                        gen = tree_dls_generator(self.tree_canvas.tree_structure, start, goal, self.dls_limit, self.tree_canvas)
                    elif algorithm == "IDS":
                        self.ids_max_depth = settings['max_depth']
                        gen = tree_ids_generator(self.tree_canvas.tree_structure, start, goal, self.ids_max_depth, self.tree_canvas)
                    elif algorithm == "Hill Climbing":
                        self.hill_climbing_iterations = settings['max_iterations']
                        gen = tree_hill_climbing_generator(self.tree_canvas.tree_structure, start, goal, self.hill_climbing_iterations, self.tree_canvas)
                    elif algorithm == "Beam Search":
                        self.beam_width = settings['beam_width']
                        gen = tree_beam_search_generator(self.tree_canvas.tree_structure, start, goal, self.beam_width, self.tree_canvas)
                else:
                    return
            else:
                if algorithm not in TREE_ALGO_MAP:
                    QMessageBox.warning(self, "Error", f"Algorithm {algorithm} not supported for tree")
                    return
                gen_func = TREE_ALGO_MAP[algorithm]
                gen = gen_func(self.tree_canvas.tree_structure, start, goal, self.tree_canvas)
            
            self.current_generator = gen
            self.current_algorithm = algorithm
            self.current_start_time = time.time()
            self.is_paused = False
            
            self.running = True
            self.timer.start(self.speed_slider.value())
            self.status_label.setText(f"Running {algorithm}...")
            
        elif self.current_canvas_type == "puzzle":
            dialog = PuzzleSolverDialog(self.puzzle_canvas, self)
            dialog.exec_()
    
    def continue_animation(self):
        if self.is_paused and self.paused_generator_state:
            self.current_generator = self.paused_generator_state
            self.current_algorithm = self.paused_algorithm
            self.is_paused = False
            
            if self.paused_canvas_type == "tree":
                self.switch_to_tree_canvas()
            elif self.paused_canvas_type == "puzzle":
                self.switch_to_puzzle_canvas()
            else:
                self.switch_to_grid_canvas()
            
            self.running = True
            self.timer.start(self.speed_slider.value())
            self.status_label.setText(f"Resumed {self.current_algorithm}")
        else:
            self.status_label.setText("No paused algorithm to continue")

    def reset_all(self):
        if self.current_canvas_type == "grid":
            self.grid_canvas.reset_all()
        elif self.current_canvas_type == "tree":
            self.tree_canvas.reset_all()
        elif self.current_canvas_type == "puzzle":
            self.puzzle_canvas.reset_to_start()
        
        self.timer.stop()
        self.running = False
        self.current_generator = None
        self.current_algorithm = None
        self.is_paused = False
        self.paused_generator_state = None
        
        self.status_label.setText("All reset")
        self.stats_label.setText("Stats: -")

    def stop_all(self):
        self.timer.stop()
        self.running = False
        self.is_paused = False
        
        if self.current_generator:
            self.paused_generator_state = self.current_generator
            self.paused_algorithm = self.current_algorithm
            self.paused_canvas_type = self.current_canvas_type
            self.is_paused = True
        
        self.current_generator = None
        self.current_algorithm = None
        
        self.status_label.setText("Stopped")

    def _step_all(self):
        if self.is_split_mode:
            self._step_split_mode()
            return
        
        if not self.current_generator:
            self.timer.stop()
            self.running = False
            self.status_label.setText("Finished")
            return
        
        try:
            event = next(self.current_generator)
            kind, data = event
            
            if kind == "visit":
                if self.current_canvas_type == "grid":
                    r, c = data
                    if self.grid_canvas.grid[r][c] not in (5, 6):
                        self.grid_canvas.grid[r][c] = 2
                    self.grid_canvas.update()
                elif self.current_canvas_type == "tree":
                    node = data
                    if node in self.tree_canvas.tree_structure['nodes']:
                        self.tree_canvas.tree_structure['nodes'][node]['visited'] = True
                    self.tree_canvas.update()
                
            elif kind == "expand":
                if self.current_canvas_type == "grid":
                    r, c = data
                    if self.grid_canvas.grid[r][c] not in (5, 6):
                        self.grid_canvas.grid[r][c] = 3
                    self.grid_canvas.update()
                elif self.current_canvas_type == "tree":
                    node = data
                    if node in self.tree_canvas.tree_structure['nodes']:
                        self.tree_canvas.tree_structure['nodes'][node]['frontier'] = True
                    self.tree_canvas.update()
                
            elif kind == "frontier":
                if self.current_canvas_type == "grid":
                    r, c = data
                    if self.grid_canvas.grid[r][c] not in (5, 6):
                        self.grid_canvas.grid[r][c] = 4
                    self.grid_canvas.update()
                elif self.current_canvas_type == "tree":
                    node = data
                    if node in self.tree_canvas.tree_structure['nodes']:
                        self.tree_canvas.tree_structure['nodes'][node]['frontier'] = True
                    self.tree_canvas.update()
                
            elif kind == "path":
                if self.current_canvas_type == "grid":
                    path = data
                    for (r, c) in path:
                        if self.grid_canvas.grid[r][c] not in (5, 6):
                            self.grid_canvas.grid[r][c] = 4
                    self.grid_canvas.update()
                    
                    elapsed = time.time() - self.current_start_time
                    self.status_label.setText(f"✅ Path found! Length: {len(path)-1}, Time: {elapsed:.2f}s")
                    self.timer.stop()
                    self.running = False
                    
                elif self.current_canvas_type == "tree":
                    path = data
                    self.tree_canvas.highlight_path(path)
                    self.tree_canvas.update()
                    
                    elapsed = time.time() - self.current_start_time
                    self.status_label.setText(f"✅ Path found! {' → '.join(path)}, Time: {elapsed:.2f}s")
                    self.timer.stop()
                    self.running = False
                    
            elif kind == "not_found":
                self.status_label.setText("❌ No path found")
                self.timer.stop()
                self.running = False
                
            elif kind == "new_depth":
                self.status_label.setText(f"Searching depth {data}...")
                
        except StopIteration:
            self.timer.stop()
            self.running = False
            self.status_label.setText("Finished (no path found)")

    def _step_split_mode(self):
        if not self.split_generators:
            self.timer.stop()
            self.btn_split_start_all.setEnabled(True)
            self.btn_split_pause_all.setEnabled(False)
            self.status_label.setText("All algorithms finished")
            return
        
        finished_indices = []
        
        for i, gen_data in list(self.split_generators.items()):
            try:
                event = next(gen_data['gen'])
                kind, data = event
                
                gen_data['steps'] += 1
                
                if kind == "visit":
                    if gen_data['type'] == 'grid':
                        r, c = data
                        if gen_data['canvas'].grid[r][c] not in (5, 6):
                            gen_data['canvas'].grid[r][c] = 2
                        gen_data['canvas'].update()
                    elif gen_data['type'] == 'tree':
                        node = data
                        if node in gen_data['canvas'].tree_structure['nodes']:
                            gen_data['canvas'].tree_structure['nodes'][node]['visited'] = True
                        gen_data['canvas'].update()
                    gen_data['nodes'] += 1
                    
                elif kind == "expand":
                    if gen_data['type'] == 'grid':
                        r, c = data
                        if gen_data['canvas'].grid[r][c] not in (5, 6):
                            gen_data['canvas'].grid[r][c] = 3
                        gen_data['canvas'].update()
                    elif gen_data['type'] == 'tree':
                        node = data
                        if node in gen_data['canvas'].tree_structure['nodes']:
                            gen_data['canvas'].tree_structure['nodes'][node]['frontier'] = True
                        gen_data['canvas'].update()
                        
                elif kind == "frontier":
                    if gen_data['type'] == 'grid':
                        r, c = data
                        if gen_data['canvas'].grid[r][c] not in (5, 6):
                            gen_data['canvas'].grid[r][c] = 4
                        gen_data['canvas'].update()
                    elif gen_data['type'] == 'tree':
                        node = data
                        if node in gen_data['canvas'].tree_structure['nodes']:
                            gen_data['canvas'].tree_structure['nodes'][node]['frontier'] = True
                        gen_data['canvas'].update()
                        
                elif kind == "step":
                    state, step = data
                    gen_data['canvas'].current_state = [row[:] for row in state]
                    gen_data['canvas'].current_step = step
                    gen_data['canvas'].update()
                    
                elif kind == "path":
                    path = data
                    
                    if gen_data['type'] == 'grid':
                        for (r, c) in path:
                            if gen_data['canvas'].grid[r][c] not in (5, 6):
                                gen_data['canvas'].grid[r][c] = 4
                        gen_data['canvas'].update()
                        
                        elapsed = time.time() - gen_data['start_time']
                        gen_data['stats_label'].setText(f"✅ {gen_data['algo_name']}: {len(path)-1} steps, {elapsed:.2f}s, {gen_data['nodes']} nodes")
                        
                    elif gen_data['type'] == 'tree':
                        gen_data['canvas'].highlight_path(path)
                        gen_data['canvas'].update()
                        
                        elapsed = time.time() - gen_data['start_time']
                        gen_data['stats_label'].setText(f"✅ {gen_data['algo_name']}: {' → '.join(path)}, {elapsed:.2f}s, {gen_data['nodes']} nodes")
                        
                    elif gen_data['type'] == 'puzzle':
                        elapsed = time.time() - gen_data['start_time']
                        gen_data['stats_label'].setText(f"✅ {gen_data['algo_name']}: {len(path)-1} steps, {elapsed:.2f}s")
                    
                    finished_indices.append(i)
                    
                elif kind == "not_found":
                    gen_data['stats_label'].setText(f"❌ {gen_data['algo_name']}: No solution")
                    finished_indices.append(i)
                    
                elif kind == "new_depth":
                    gen_data['stats_label'].setText(f"🔍 {gen_data['algo_name']}: Depth {data}")
                    
            except StopIteration:
                gen_data['stats_label'].setText(f"⚠️ {gen_data['algo_name']}: Finished")
                finished_indices.append(i)
        
        # Remove finished generators
        for i in finished_indices:
            if i in self.split_generators:
                del self.split_generators[i]
                self.split_panels[i]['is_finished'] = True
        
        # Update status
        running_count = len(self.split_generators)
        if running_count == 0:
            self.timer.stop()
            self.btn_split_start_all.setEnabled(True)
            self.btn_split_pause_all.setEnabled(False)
            self.status_label.setText("All algorithms finished")
        else:
            self.status_label.setText(f"{running_count} algorithm(s) still running")

    def generate_maze_all(self):
        if self.current_canvas_type == "grid":
            density = 0.3
            self.grid_canvas.generate_maze(density)
            self.status_label.setText(f"Maze generated with {density*100:.0f}% walls")
        else:
            self.status_label.setText("Generate maze only works in Grid mode")

    def save_map_dialog(self):
        filepath, _ = QFileDialog.getSaveFileName(
            self, "Save Map", "", "JSON Files (*.json);;Text Files (*.txt)"
        )
        
        if not filepath:
            return
        
        try:
            if self.current_canvas_type == "tree":
                success, message = self.tree_canvas.save_tree_to_file(filepath)
                if success:
                    self.status_label.setText(f"Tree saved to {os.path.basename(filepath)}")
                else:
                    QMessageBox.warning(self, "Error", f"Failed to save tree:\n{message}")
                    
            elif self.current_canvas_type == "grid":
                data = {
                    'cells': self.grid_canvas.grid,
                    'start': self.grid_canvas.start,
                    'goal': self.grid_canvas.goal,
                    'view_mode': self.grid_canvas.view_mode
                }
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2)
                
                self.status_label.setText(f"Grid saved to {os.path.basename(filepath)}")
                
            elif self.current_canvas_type == "puzzle":
                data = {
                    'type': 'puzzle',
                    'start_state': self.puzzle_canvas.start_state,
                    'goal_state': self.puzzle_canvas.goal_state,
                    'current_state': self.puzzle_canvas.current_state
                }
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2)
                
                self.status_label.setText(f"8-Puzzle saved to {os.path.basename(filepath)}")
                
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to save file:\n{str(e)}")

    def do_compare(self):
        if self.current_canvas_type == "grid":
            if not self.grid_canvas.start or not self.grid_canvas.goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal first.")
                return
            
            algorithms = ["BFS", "DFS", "UCS", "Greedy", "A*"]
            results = []
            
            self.status_label.setText("Running comparison...")
            QApplication.processEvents()
            
            for algo in algorithms:
                try:
                    start_time = time.time()
                    
                    if algo == "BFS":
                        gen = bfs_generator(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                    elif algo == "DFS":
                        gen = dfs_generator(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                    elif algo == "UCS":
                        gen = ucs_generator(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                    elif algo == "Greedy":
                        gen = greedy_generator(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                    elif algo == "A*":
                        gen = astar_generator(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
                    
                    visited_count = 0
                    path_length = 0
                    found = False
                    
                    for kind, data in gen:
                        if kind == "visit":
                            visited_count += 1
                        elif kind == "path":
                            path_length = len(data) - 1
                            found = True
                            break
                    
                    elapsed = time.time() - start_time
                    
                    if found:
                        results.append([algo, f"{elapsed:.3f}", visited_count, path_length])
                    else:
                        results.append([algo, f"{elapsed:.3f}", visited_count, "No path"])
                        
                except Exception as e:
                    results.append([algo, "Error", 0, str(e)])
            
            dialog = CompareDialog(results, self)
            dialog.exec_()
            self.status_label.setText("Comparison complete")
            
        else:
            QMessageBox.information(self, "Info", "Comparison only available in Grid mode")

    def show_problem_analysis(self):
        if self.current_canvas_type == "grid":
            if not self.grid_canvas.start or not self.grid_canvas.goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal first.")
                return
            
            report = run_ai_agent(self.grid_canvas.grid, self.grid_canvas.start, self.grid_canvas.goal)
            
            analysis = report['analysis']
            recommendations = report['recommendations']
            
            info_text = f"""
            📊 Problem Analysis:
            
            Map Statistics:
            • Wall Density: {analysis['wall_ratio'] * 100:.1f}%
            • Manhattan Distance: {analysis['distance']}
            • Branching Factor: {analysis['branching']:.2f}
            • Narrow Corridors: {analysis['narrow_ratio'] * 100:.1f}%
            
            AI Recommendations:
            """
            
            for rec in recommendations:
                info_text += f"• {rec}\n"
            
            info_text += f"\n{report['summary']}"
            
            QMessageBox.information(self, "Problem Analysis", info_text)
            
        elif self.current_canvas_type == "tree":
            start = self.tree_canvas.get_start_node()
            goal = self.tree_canvas.get_goal_node()
            
            if not start or not goal:
                QMessageBox.warning(self, "Error", "Set Start and Goal nodes first.")
                return
            
            dialog = AIAgentDialog(self.tree_canvas.tree_structure, start, goal, self)
            dialog.exec_()
            
        elif self.current_canvas_type == "puzzle":
            current_state = self.puzzle_canvas.get_state()
            manhattan = self.puzzle_canvas.manhattan_distance(current_state)
            misplaced = self.puzzle_canvas.misplaced_tiles(current_state)
            solvable = self.puzzle_canvas.is_solvable(current_state)
            
            analysis_text = f"""
            🧩 8-Puzzle Analysis:
            
            Current State:
            • Manhattan Distance: {manhattan}
            • Misplaced Tiles: {misplaced}
            • Solvable: {'Yes' if solvable else 'No'}
            
            Recommended Algorithms:
            """
            
            if manhattan <= 3:
                analysis_text += "• BFS - Quick solution for simple cases\n"
            if misplaced <= 2:
                analysis_text += "• Greedy - Effective with few misplaced tiles\n"
            analysis_text += "• A* with Manhattan - Optimal solution\n"
            analysis_text += "• IDS - Memory efficient for larger states\n"
            
            if not solvable:
                analysis_text += "\n⚠️ Warning: This state is unsolvable!"
            
            QMessageBox.information(self, "8-Puzzle Analysis", analysis_text)

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()