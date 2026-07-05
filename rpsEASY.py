import PySimpleGUI as sg
import random
import time

sg.theme("DarkBrown1")

start=False

player={
    "name": "Player",
    "score":0,
    "choice":""
}

computer={
    "name": "DeepSeek",
    "score": 0,
    "choice": ""
}

rock='GUI/images/1.png'
paper='GUI/images/2.png'
scissor='GUI/images/3.png'
question='GUI/images/questionMark.png'

column1=[
    [sg.Image(question,key='-CIMAGE-')],
    [sg.Text(computer['name'],font=('Mono',30))]
    ]

column2=[
    [sg.Text()],
    [sg.Text()],
    [sg.Text()],
    [sg.Text()],
    [sg.Text('VS',font=('Mono',80))],
    [sg.Text()],
    [sg.Text()],
    [sg.Text(f"{computer['score']}:{player['score']}",font=('Mono',30),key='-SCORES-')]
    ]

column3=[
    [sg.Image(question,key='-PIMAGE-')],
    [sg.Text(player['name'],font=('Mono',30))],
    ]


rps_layout=[
    [sg.Text("Rock Scissor Paper",font=('Mono',50),size=(25,1),justification='center')],
    [sg.HorizontalSeparator()],
    [sg.Push(),sg.Column(column1,element_justification='c'),sg.Push(),sg.Column(column2,element_justification='c'),sg.Push(),sg.Column(column3,element_justification='c'),sg.Push()],
    [sg.Push(),sg.Button('Rock',size=(30,10),key='-ROCK-'),sg.Button('Paper',size=(30,10),key='-PAPER-'),sg.Button('Scissor',size=(30,10),key='-SCISSOR-'),sg.Push()]
    ]

window = sg.Window('Rock Paper Scissor 1.0', rps_layout)

def scoreCheck(pc,cc):
    if pc==question and cc==question:
        pass
    elif pc==rock and cc == paper:
        computer['score']+=1
    elif pc==scissor and cc == rock:
        computer['score']+=1
    elif pc==paper and cc == scissor:
        computer['score']+=1
    elif pc==cc:
        pass
    else:
        player['score']+=1

def update_window():
    pc=player['choice']
    cc=computer['choice']
    window['-PIMAGE-'].update(player['choice'])
    window['-CIMAGE-'].update(computer['choice'])
    scoreCheck(pc,cc)
    window['-SCORES-'].update(f'{computer["score"]}:{player["score"]}')

def reset():
    window['-CIMAGE-'].update(question)
    window['-PIMAGE-'].update(question)
    player['choice']=question
    computer['choice']=question
    computer['score']=0
    player['score']=0
    update_window()

while True:
    event, values = window.read()
    
    if event == sg.WIN_CLOSED:
        break
    
    if event=='-ROCK-':
        player['choice']=rock
        computer['choice']=random.choice([rock,paper,scissor])
    
    if event=='-PAPER-':
        player['choice']=paper
        computer['choice']=random.choice([rock,paper,scissor])
    
    if event=='-SCISSOR-':
        player['choice']=scissor
        computer['choice']=random.choice([rock,paper,scissor])
    
    update_window()
    
    if player['score']>=10:
        sg.popup("Player Wins")
        reset()
    
    if computer['score']>=10:
        sg.popup("Computer Wins")
        reset()
window.close()