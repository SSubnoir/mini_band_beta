import tkinter as tk
from tkinter import *
import tkinter.font as tkFont 
from functools import partial
import pygame

# python prototype_gui.py

# declare the root window
root = tk.Tk()

class start(tk.Frame):
    def __init__(self):

        # create storage for the tempo value
        self.tempo = 250

        # initialize the mixer and audio sounds
        pygame.mixer.init()
        pygame.mixer.set_num_channels(29)
        self.audio_event_queue = []

        self.bass_notes = [pygame.mixer.Sound('audio_files/bass_c.wav'),
                           pygame.mixer.Sound('audio_files/bass_c#.wav'),
                           pygame.mixer.Sound('audio_files/bass_d.wav'),
                           pygame.mixer.Sound('audio_files/bass_d#.wav'),
                           pygame.mixer.Sound('audio_files/bass_e.wav'),
                           pygame.mixer.Sound('audio_files/bass_f.wav'),
                           pygame.mixer.Sound('audio_files/bass_f#.wav'),
                           pygame.mixer.Sound('audio_files/bass_g.wav'),
                           pygame.mixer.Sound('audio_files/bass_g#.wav'),
                           pygame.mixer.Sound('audio_files/bass_a.wav'),
                           pygame.mixer.Sound('audio_files/bass_a#.wav'),
                           pygame.mixer.Sound('audio_files/bass_b.wav'),
                           ]
        for note in self.bass_notes:
            note.set_volume(1.0)

        self.drum_notes = [pygame.mixer.Sound('audio_files/drum_kick.wav'),
                           pygame.mixer.Sound('audio_files/drum_snare.wav'),
                           pygame.mixer.Sound('audio_files/drum_hihat.wav'),
                           pygame.mixer.Sound('audio_files/drum_tom.wav'),
                           pygame.mixer.Sound('audio_files/drum_tambourine.wav')
                           ]
        for note in self.drum_notes:
            note.set_volume(0.6)

        self.keys_notes = [pygame.mixer.Sound('audio_files/keys_c.wav'),
                            pygame.mixer.Sound('audio_files/keys_c#.wav'),
                            pygame.mixer.Sound('audio_files/keys_d.wav'),
                            pygame.mixer.Sound('audio_files/keys_d#.wav'),
                            pygame.mixer.Sound('audio_files/keys_e.wav'),
                            pygame.mixer.Sound('audio_files/keys_f.wav'),
                            pygame.mixer.Sound('audio_files/keys_f#.wav'),
                            pygame.mixer.Sound('audio_files/keys_g.wav'),
                            pygame.mixer.Sound('audio_files/keys_g#.wav'),
                            pygame.mixer.Sound('audio_files/keys_a.wav'),
                            pygame.mixer.Sound('audio_files/keys_a#.wav'),
                            pygame.mixer.Sound('audio_files/keys_b.wav'),
                            ]
        for note in self.keys_notes:
            note.set_volume(0.3)

        # create 2 grids, one to store the values of activated notes, and another to store the buttons to activate each value
        self.playerGridArray = [[-1 for x in range(12)] for x in range(32)]
        self.playerButtonGridArray = [[-1 for x in range(12)] for x in range(32)]

        # create 2 grids, one to store the values of activated notes, and another to store the buttons to activate each value
        self.drumPlayerGridArray = [[-1 for x in range(5)] for x in range(32)]
        self.drumPlayerButtonGridArray = [[-1 for x in range(5)] for x in range(32)]

        # create 2 grids, one to store the values of activated notes, and another to store the buttons to activate each value
        self.keysPlayerGridArray = [[-1 for x in range(12)] for x in range(32)]
        self.keysPlayerButtonGridArray = [[-1 for x in range(12)] for x in range(32)]

        tkFont.names()
        cool_font = tkFont.Font(family="system", size=14, weight=tkFont.BOLD)

        content = tk.Frame(root, bg="#141133")
        root.title("MiniBand Composer (Beta Version)")
    
        # create the top row of buttons
        topFrame = tk.Frame(content, borderwidth=5, relief="ridge", height= 40, width= 1280, bg="#141133")
        topSpacer1 = tk.Frame(topFrame, bg="#141133")
        topSpacer2 = tk.Frame(topFrame, bg="#141133")
        playButton = tk.Button(topFrame, text='Play', command=self.playSong, highlightbackground="#141133", fg="#141133", cursor="dotbox", font= cool_font)
        stopButton = tk.Button(topFrame, text='Stop', command=self.stopSong, highlightbackground="#141133", fg="#141133", cursor="dotbox", font= cool_font)
        saveButton = tk.Button(topFrame, text='Save', command=self.saveSong, highlightbackground="#141133", fg="#141133", cursor="dotbox", font= cool_font)
        loadButton = tk.Button(topFrame, text='Load', command=self.loadSong, highlightbackground="#141133", fg="#141133", cursor="dotbox", font= cool_font)
        clearButton = tk.Button(topFrame, text='Clear All', command=self.clearSong, highlightbackground="#141133", fg="#141133", cursor="dotbox", font= cool_font)
    
        # create the middle section for note writing
        playerFrame = tk.Frame(content, borderwidth=5, relief="ridge", height= 298, width= 1280, bg="#141133")
        playerGrid = tk.Frame(playerFrame, borderwidth=5, relief="ridge", bg="#1E3358")
        playerSide = tk.Frame(playerFrame, borderwidth=5, relief="ridge", height= 298, width= 250, bg="#1E3358")
        playerSideLabel = tk.Label(playerSide, bg="#1E3358", font= cool_font, text="Instrument: Bass\n" \
            "Notes are in ascending order,\nstarting at C,\nand ending at B,\nsharps/flats included.")

        # create the middle section for drum note writing
        drumPlayerFrame = tk.Frame(content, borderwidth=5, relief="ridge", height= 130, width= 1280, bg="#0F2A0F")
        drumPlayerGrid = tk.Frame(drumPlayerFrame, borderwidth=5, relief="ridge", bg="#155005")
        drumPlayerSide = tk.Frame(drumPlayerFrame, borderwidth=5, relief="ridge", height= 130, width= 250, bg="#155005")
        drumPlayerSideLabel = tk.Label(drumPlayerSide, bg="#155005", font= cool_font, text="Instrument: Drums\n" \
            "Parts in descending order:\nTambourine,\nTom,\nHi Hat,\nSnare,\nKick")

        # create the middle section for note writing
        keysPlayerFrame = tk.Frame(content, borderwidth=5, relief="ridge", height= 298, width= 1280, bg="#141133")
        keysPlayerGrid = tk.Frame(keysPlayerFrame, borderwidth=5, relief="ridge", bg="#1E3358")
        keysPlayerSide = tk.Frame(keysPlayerFrame, borderwidth=5, relief="ridge", height= 298, width= 250, bg="#1E3358")
        keysPlayerSideLabel = tk.Label(keysPlayerSide, bg="#1E3358", font= cool_font, text="Instrument: Keys\n" \
            "Notes are in ascending order,\nstarting at C,\nand ending at B,\nsharps/flats included.")
    
        # create the bottom section
        bottomFrame = tk.Frame(content, borderwidth=5, relief="ridge", height= 360, width= 1280, bg="#141133")
    
    
        # fill the grid of buttons in the same dimensions as the storage grid
        for x in range(32):
            for y in range(12):
                arg_command = partial(self.updateGrid, x, y)
                if (x % 4 == 0):
                    self.playerButtonGridArray[x][y] = tk.Checkbutton(playerGrid, text='', command=arg_command, bg="#000000", cursor="dotbox")
                elif (y in [1,3,6,8,10]):
                    self.playerButtonGridArray[x][y] = tk.Checkbutton(playerGrid, text='', command=arg_command, bg="#141133", cursor="dotbox")
                else:
                    self.playerButtonGridArray[x][y] = tk.Checkbutton(playerGrid, text='', command=arg_command, bg="#1E3358", cursor="dotbox")
                self.playerButtonGridArray[x][y].grid(column=x,row=12-y)      

        # fill the grid of buttons in the same dimensions as the storage grid
        for x in range(32):
            for y in range(5):
                arg_command = partial(self.updateDrumGrid, x, y)
                if (x % 4 == 0):
                    self.drumPlayerButtonGridArray[x][y] = tk.Checkbutton(drumPlayerGrid, text='', command=arg_command, bg="#000000", cursor="dotbox")
                else:
                    self.drumPlayerButtonGridArray[x][y] = tk.Checkbutton(drumPlayerGrid, text='', command=arg_command, bg="#10"+str(19+y*20)+"05", cursor="dotbox")
                self.drumPlayerButtonGridArray[x][y].grid(column=x,row=5-y)

        # fill the grid of buttons in the same dimensions as the storage grid
        for x in range(32):
            for y in range(12):
                arg_command = partial(self.updateKeysGrid, x, y)
                if (x % 4 == 0):
                    self.keysPlayerButtonGridArray[x][y] = tk.Checkbutton(keysPlayerGrid, text='', command=arg_command, bg="#000000", cursor="dotbox")
                elif (y in [1,3,6,8,10]):
                    self.keysPlayerButtonGridArray[x][y] = tk.Checkbutton(keysPlayerGrid, text='', command=arg_command, bg="#141133", cursor="dotbox")
                else:
                    self.keysPlayerButtonGridArray[x][y] = tk.Checkbutton(keysPlayerGrid, text='', command=arg_command, bg="#1E3358", cursor="dotbox")
                self.keysPlayerButtonGridArray[x][y].grid(column=x,row=12-y)      
    
        # setting up the main individual locations of every section
        content.grid(column=0, row=0)
    
        topFrame.grid(column=0, row=0, columnspan=10, rowspan=1, sticky="NWES")
        topSpacer1.grid(column=0, row=0, columnspan=1, rowspan=1, sticky="NWS")
        playButton.grid(column=1, row=0, columnspan=1, rowspan=1, sticky="E")
        stopButton.grid(column=2, row=0, columnspan=1, rowspan=1, sticky="E")
        saveButton.grid(column=3, row=0, columnspan=1, rowspan=1, sticky="E")
        loadButton.grid(column=4, row=0, columnspan=1, rowspan=1, sticky="E")
        clearButton.grid(column=5, row=0, columnspan=1, rowspan=1, sticky="E")
        topSpacer2.grid(column=6, row=0, columnspan=1, rowspan=1, sticky="NES")
    
        playerFrame.grid(column=0, row=1, columnspan=4, rowspan=1, sticky="NWES")
        playerGrid.grid(column=1, row=0, columnspan=1, rowspan=1, sticky="W")
        playerSide.grid(column=0, row=0, columnspan=1, rowspan=1, sticky="W")
        playerSideLabel.place(relx=0.5,rely=0.5,anchor=tk.CENTER)

        drumPlayerFrame.grid(column=0, row=2, columnspan=4, rowspan=1, sticky="NWES")
        drumPlayerGrid.grid(column=1, row=0, columnspan=1, rowspan=1, sticky="W")
        drumPlayerSide.grid(column=0, row=0, columnspan=1, rowspan=1, sticky="W")
        drumPlayerSideLabel.place(relx=0.5,rely=0.5,anchor=tk.CENTER)

        keysPlayerFrame.grid(column=0, row=3, columnspan=4, rowspan=1, sticky="NWES")
        keysPlayerGrid.grid(column=1, row=0, columnspan=1, rowspan=1, sticky="W")
        keysPlayerSide.grid(column=0, row=0, columnspan=1, rowspan=1, sticky="W")
        keysPlayerSideLabel.place(relx=0.5,rely=0.5,anchor=tk.CENTER)
    
        bottomFrame.grid(column=0, row=4, columnspan=4, rowspan=1, sticky="NWES")
    
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)

    # play button command
    def playSong(self):
        for x in range(32):
            self.var = self.tempo*x
            for y in range(12):
                if (self.playerGridArray[x][y] == 1):
                    arg_command = partial(self.playNote, y)
                    self.audio_event_queue.append(root.after(self.var, arg_command))
            for y in range(5):
                if (self.drumPlayerGridArray[x][y] == 1):
                    arg_command = partial(self.playNote, y+12)
                    self.audio_event_queue.append(root.after(self.var, arg_command))
            for y in range(12):
                if (self.keysPlayerGridArray[x][y] == 1):
                    arg_command = partial(self.playNote, y+17)
                    self.audio_event_queue.append(root.after(self.var, arg_command))
        self.var = self.tempo*32
        self.audio_event_queue.append(root.after(self.var, self.playSong))

    def playNote(self, y):
        if (y < 12):
            pygame.mixer.Channel(y).play(self.bass_notes[y])
        elif (y < 17):
            pygame.mixer.Channel(y).play(self.drum_notes[y-12])
        else:
            pygame.mixer.Channel(y).play(self.keys_notes[y-17])

    def stopSong(self):
        for event in self.audio_event_queue:
            root.after_cancel(event)
        self.audio_event_queue.clear()

    def saveSong(self):
        with open("savedSong.txt", "w") as txt_file:
            for line in self.playerGridArray:
                txt_file.write(" ".join(str(line)) + "\n")
            for line in self.drumPlayerGridArray:
                txt_file.write(" ".join(str(line)) + "\n")
            for line in self.keysPlayerGridArray:
                txt_file.write(" ".join(str(line)) + "\n")

    def loadSong(self):
        with open("savedSong.txt", "r") as txt_file:
            temp_lines = [line.strip()[1:len(line)-2].split(",") for line in txt_file]
            for x in range(32):
                for y in range(12):
                    self.playerButtonGridArray[x][y].deselect()
                    self.playerGridArray[x][y] = int(temp_lines[x][y].replace(" ", ""))
                    if (self.playerGridArray[x][y] == 1):
                        self.playerButtonGridArray[x][y].select()
            for x in range(32,64):
                for y in range(5):
                    self.drumPlayerButtonGridArray[x-32][y].deselect()
                    self.drumPlayerGridArray[x-32][y] = int(temp_lines[x][y].replace(" ", ""))
                    if (self.drumPlayerGridArray[x-32][y] == 1):
                        self.drumPlayerButtonGridArray[x-32][y].select()
            for x in range(64,96):
                for y in range(12):
                    self.keysPlayerButtonGridArray[x-64][y].deselect()
                    self.keysPlayerGridArray[x-64][y] = int(temp_lines[x][y].replace(" ", ""))
                    if (self.keysPlayerGridArray[x-64][y] == 1):
                        self.keysPlayerButtonGridArray[x-64][y].select()

    def clearSong(self):
        for x in range(32):
            for y in range(12):
                self.playerButtonGridArray[x][y].deselect()
                self.playerGridArray[x][y] = -1
                self.keysPlayerButtonGridArray[x][y].deselect()
                self.keysPlayerGridArray[x][y] = -1
            for y in range(5):
                self.drumPlayerButtonGridArray[x][y].deselect()
                self.drumPlayerGridArray[x][y] = -1          

    # function to update a value in the note array when a button in the button grid is pressed
    def updateGrid(self, x, y):
        self.playerGridArray[x][y] = self.playerGridArray[x][y] * -1
        self.playNote(y)

    # function to update a value in the note array when a button in the button grid is pressed
    def updateDrumGrid(self, x, y):
        self.drumPlayerGridArray[x][y] = self.drumPlayerGridArray[x][y] * -1
        self.playNote(y+12)

    # function to update a value in the note array when a button in the button grid is pressed
    def updateKeysGrid(self, x, y):
        self.keysPlayerGridArray[x][y] = self.keysPlayerGridArray[x][y] * -1
        self.playNote(y+17)

window = start()
# call the mainloop
root.mainloop()