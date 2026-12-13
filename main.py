from math_base import Math
from pathlib import Path


import flet as ft


def main(page: ft.Page):
    """Initialize shit for app"""
    page.title = "Math Exercise"
    game_regime = ft.Text(value="*")
    path = Path('hight_score.txt')
    if not path.exists():
        path.write_text("0")
    math = Math()
    level = ft.Text(value= 1)
    score_point = ft.Text(value=0)
    hight_score_points = ft.Text(value=int(path.read_text()))
    math.mult_number(int(level.value))
    
    def answer_judge():
        """Judge input value"""
        try:
            user_answer = int(answer_input.value)
        except ValueError:
            incorect_input()
            return
        if user_answer == math.result:
            correct_answer()       
        else:
            wrong_answer()
        page.update()
        
    def incorect_input():
        """Answer on incorect input"""
        correct_shower.visible = True
        correct_shower.value = "Please enter a valid number"
        correct_shower.color = ft.Colors.RED_900
        answer_input.value = "" 
        page.update()
        
    def correct_answer():
        """Answer on correct aswer"""
        correct_shower.visible = True
        correct_shower.value = "Correct"
        correct_shower.color = ft.Colors.GREEN_900
        score_increase()
        regime_correctr()
        answer_input.value = ""
        page.update
        
    def wrong_answer():
        """Answer on wrong aswer"""
        correct_shower.visible = True
        correct_shower.value = "Wrong"
        correct_shower.color = ft.Colors.RED_900
        answer_input.value = "" 
        score_lower()  
    
        
    def button_clicked(e):
        """Registrate click of buttons"""
        data = e.control.content
        if data == "+" and level.value < 5:
            increase_dif_level()
        elif data == "+" and level.value == 5:
            max_dif_level()    
        
        if data == "-" and level.value > 1:
            lower_dif_level()
        elif data == "-" and level.value == 1:
            min_dif_level()
            
        if data == "Change":
            regime_correctr()
        
        if data == "Plus":
            game_regime.value = '+'
            math.plus_number(int(level.value))
            result.value = f"{math.first_number} + {math.second_number}"
               
        if data == "Minus":
            game_regime.value = "-"
            math.minus_number(int(level.value))
            result.value = f"{math.first_number} - {math.second_number}"
            
        if data == "Miliply":
            game_regime.value = "*"
            math.mult_number(int(level.value))
            result.value = f"{math.first_number} * {math.second_number}" 
            
        if data == "Divide":
            game_regime.value = "/"
            math.divide_numbers(int(level.value))
            result.value = f"{math.first_number} / {math.second_number}" 
        

        
        
    def increase_dif_level():
        """Increase difficult level"""
        level.value = level.value + 1
        regime_correctr()
        page.update()
        
            
    def max_dif_level():
        """Show achivment of max level"""
        correct_shower.visible = True
        correct_shower.value = "You have max level yet"
        correct_shower.color = ft.Colors.RED_900
            
    
    def lower_dif_level():
        """Lower difficult level"""
        level.value = level.value - 1
        regime_correctr()
        page.update()         
            
            
    def min_dif_level():
        """Show achivment of min level"""
        correct_shower.visible = True
        correct_shower.value = "You have min level yet"
        correct_shower.color = ft.Colors.RED_900
        
     
      
    def score_increase():
        """Increase score"""
        score_point.value = score_point.value + 1
        score.value = f"Score: {score_point.value}"
        if hight_score_points.value <= score_point.value:
            hight_score_increase()
    
    def hight_score_increase():
        """Increase hight score"""
        hight_score_points.value = score_point.value
        hight_score.value = f"Hight Score: {hight_score_points.value}"
        path.write_text(str(hight_score_points.value))
            
            
    def score_lower():
        "Lower score"
        score_point.value = 0
        score.value = f"Score: {score_point.value}"
    
    
        
    def regime_correctr():
        "Change regime for all ocurance"
        if game_regime.value == "+":
            math.plus_number(int(level.value))
            result.value = f"{math.first_number} + {math.second_number}"
        if game_regime.value == "-":
            math.minus_number(int(level.value))
            result.value = f"{math.first_number} - {math.second_number}"
        if game_regime.value == "*":
            math.mult_number(int(level.value))
            result.value = f"{math.first_number} * {math.second_number}"
        if game_regime.value == "/":
            math.divide_numbers(int(level.value))
            result.value = f"{math.first_number} / {math.second_number}"
    
    
            
    page.add(
            ft.Text(value="Game reggime"),
            ft.Row(
                controls=[
                    ft.Button("Plus", on_click=button_clicked),
                    ft.Button("Minus", on_click=button_clicked),
                    ft.Button("Miliply", on_click=button_clicked),
                    ft.Button("Divide", on_click=button_clicked),
                ]
            )
        )
    
        
    page.add(
        ft.Text(value="Difficult Level"),
        ft.Row(
            controls=[
                ft.Button("+", on_click=button_clicked),
                level,
                ft.Button("-", on_click=button_clicked),
                ft.Button("Change", on_click=button_clicked)
            ]
        )
    )
    
    
    result = ft.Text(value = f"{math.first_number} * {math.second_number}")
        
    answer_input = ft.TextField(label="Enter your answer",
                                autofocus=True,
                                on_submit=answer_judge)
    
    correct_shower = ft.Text(value="",
                             visible=False)
    
    score = ft.Text(value=f"Score: {score_point.value}")
    
    
    hight_score = ft.Text(value=f"Hight Score: {hight_score_points.value}")
    
        
    page.add(result, answer_input, correct_shower, score, hight_score)
     
            
if __name__ == "__main__":
    ft.run(main)
    
