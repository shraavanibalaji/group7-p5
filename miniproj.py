import wx
import re
import csv
import random
from collections import Counter



app=wx.App()
# ------------------------------------------

movies = []

def add_movie(event, title_txt, year_txt, genre_txt, listbox):
    title = title_txt.GetValue()
    year = year_txt.GetValue()
    genre = genre_txt.GetValue()

    if title and year and genre:
        movies.append((title, year, genre))
        listbox.Append(f"{title} ({year}) - {genre}")
        title_txt.SetValue("")
        year_txt.SetValue("")
        genre_txt.SetValue("")
    else:
        wx.MessageBox("Please enter Title, Year, and Genre", "Input Error", wx.ICON_WARNING)


def search_movie(event, search_txt, listbox):
    term = search_txt.GetValue().lower()
    listbox.Clear()

    for title, year, genre in movies:
        if term in title.lower():
            listbox.Append(f"{title} ({year}) - {genre}")

    if listbox.GetCount() == 0:
        listbox.Append("No results found")
#def sakshi():
 #   frame5.Destroy()
  #  intro_screen()

def main():
    app = wx.App()
    frame5 = wx.Frame(None, title="Simple Movie Database", size=(500, 400))
    panel5 = wx.Panel(frame5)
    vbox = wx.BoxSizer(wx.VERTICAL)

    # Input fields (NO placeholder)
    title_txt = wx.TextCtrl(panel5, value="Title")
    year_txt = wx.TextCtrl(panel5, value="Year")
    genre_txt = wx.TextCtrl(panel5, value="Genre")

    vbox.Add(title_txt, 0, wx.EXPAND | wx.ALL, 5)
    vbox.Add(year_txt, 0, wx.EXPAND | wx.ALL, 5)
    vbox.Add(genre_txt, 0, wx.EXPAND | wx.ALL, 5)

    # Buttons
    add_btn = wx.Button(panel5, label="Add Movie")
    search_btn = wx.Button(panel5, label="Search")
    sak=wx.Button(panel5,label='shreya')
    vbox.Add(add_btn, 0, wx.EXPAND | wx.ALL, 5)
    vbox.Add(search_btn, 0, wx.EXPAND | wx.ALL, 5)
    vbox.Add(sak, 0, wx.EXPAND | wx.ALL, 5)
    def shr_eya(event):
        frame5.Destroy()
        shr_eya()



    # Search field
    search_txt = wx.TextCtrl(panel5, value="Search Title")
    vbox.Add(search_txt, 0, wx.EXPAND | wx.ALL, 5)

    # Results listbox
    listbox = wx.ListBox(panel5)
    vbox.Add(listbox, 1, wx.EXPAND | wx.ALL, 5)

    panel5.SetSizer(vbox)
    frame5.Centre()
    #frame5.Show()
    #def shr_eya():
     #   frame5.Destroy()
      #  Shreya()


    # Event bindings
    add_btn.Bind(wx.EVT_BUTTON,
                 lambda evt: add_movie(evt, title_txt, year_txt, genre_txt, listbox))
    search_btn.Bind(wx.EVT_BUTTON,
                    lambda evt: search_movie(evt, search_txt, listbox))
    sak.Bind(wx.EVT_BUTTON,shr_eya)
    frame5.Show()

    app.MainLoop()
main()

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------------------#
def Shreya():

    COLUMNS = ["Title", "Artist", "Album", "Duration"]  # Duration format mm:ss
    playlist = []  # global playlist
    listbox = None  # will hold wx.ListCtrl


    def parse_duration(dur):
        """Convert mm:ss to seconds (int). Returns None on bad format."""
        try:
            mm, ss = dur.strip().split(":")
            return int(mm) * 60 + int(ss)
        except:
            return None


    def format_duration(seconds):
        mm = seconds // 60
        ss = seconds % 60
        return f"{mm:02d}:{ss:02d}"


    def refresh_listbox():
        listbox.DeleteAllItems()
        for row in playlist:
            idx = listbox.InsertItem(listbox.GetItemCount(), row["Title"])
            listbox.SetItem(idx, 1, row["Artist"])
            listbox.SetItem(idx, 2, row["Album"])
            listbox.SetItem(idx, 3, row["Duration"])


    def on_add(event):
        dlg = wx.Dialog(None, title="Add Song")
        sizer = wx.BoxSizer(wx.VERTICAL)
        inputs = {}

        for field in COLUMNS:
            row = wx.BoxSizer(wx.HORIZONTAL)
            lbl = wx.StaticText(dlg, label=field + ":", size=(80, -1))
            txt = wx.TextCtrl(dlg)
            row.Add(lbl, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 6)
            row.Add(txt, 1, wx.ALL | wx.EXPAND, 6)
            sizer.Add(row, 0, wx.EXPAND)
            inputs[field] = txt

        btns = dlg.CreateButtonSizer(wx.OK | wx.CANCEL)
        sizer.Add(btns, 0, wx.CENTER | wx.ALL, 10)
        dlg.SetSizerAndFit(sizer)

        if dlg.ShowModal() == wx.ID_OK:
            song = {k: v.GetValue().strip() for k, v in inputs.items()}
            if parse_duration(song["Duration"]) is None:
                wx.MessageBox("Duration must be in mm:ss format", "Invalid Duration", wx.OK | wx.ICON_ERROR)
            else:
                playlist.append(song)
                refresh_listbox()
        dlg.Destroy()


    def on_remove(event):
        idx = listbox.GetFirstSelected()
        if idx == -1:
            wx.MessageBox("Select a song to remove", "Info", wx.OK)
            return
        playlist.pop(idx)
        refresh_listbox()


    def on_save(event):
        with wx.FileDialog(
            None, "Save playlist",
            wildcard="CSV files (*.csv)|*.csv",
            style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT
        ) as fd:
            if fd.ShowModal() == wx.ID_CANCEL:
                return
            try:
                with open(fd.GetPath(), "w", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=COLUMNS)
                    writer.writeheader()
                    writer.writerows(playlist)
                wx.MessageBox("Saved successfully", "Saved")
            except Exception as e:
                wx.MessageBox(str(e), "Error", wx.OK | wx.ICON_ERROR)


    def on_load(event):
        with wx.FileDialog(
            None, "Load playlist",
            wildcard="CSV files (*.csv)|*.csv",
            style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
        ) as fd:
            if fd.ShowModal() == wx.ID_CANCEL:
                return
            try:
                with open(fd.GetPath(), encoding="utf-8") as f:
                    nonlocal playlist
                    playlist = list(csv.DictReader(f))
                refresh_listbox()
            except Exception as e:
                wx.MessageBox(str(e), "Error", wx.OK | wx.ICON_ERROR)


    def sort_by(key):
        if key == "Duration":
            playlist.sort(key=lambda r: parse_duration(r["Duration"]) or 0)
        else:
            playlist.sort(key=lambda r: r[key].lower())
        refresh_listbox()


    def on_shuffle(event):
        random.shuffle(playlist)
        refresh_listbox()


    def on_analytics(event):
        if not playlist:
            wx.MessageBox("Playlist is empty", "Info")
            return

        total_seconds = sum(parse_duration(r["Duration"]) or 0 for r in playlist)
        artists = Counter(r["Artist"] for r in playlist)

        msg = (
            f"Total Songs: {len(playlist)}\n"
            f"Total Duration: {format_duration(total_seconds)}\n\n"
            "Top Artists:\n"
        )
        for artist, count in artists.most_common(3):
            msg += f"{artist} - {count}\n"

        wx.MessageBox(msg, "Analytics")


    def build_gui():
        frame6 = wx.Frame(None, title="Music Playlist Manager", size=(700, 450))
        panel6 = wx.Panel(frame6)

        nonlocal listbox
        listbox = wx.ListCtrl(panel6, style=wx.LC_REPORT | wx.BORDER_SUNKEN)
        for i, col in enumerate(COLUMNS):
            listbox.InsertColumn(i, col, width=150)

        add_btn = wx.Button(panel6, label="Add Song")
        remove_btn = wx.Button(panel6, label="Remove Selected")
        save_btn = wx.Button(panel6, label="Save CSV")
        load_btn = wx.Button(panel6, label="Load CSV")
        sort_title_btn = wx.Button(panel6, label="Sort by Title")
        sort_artist_btn = wx.Button(panel6, label="Sort by Artist")
        sort_duration_btn = wx.Button(panel6, label="Sort by Duration")
        shuffle_btn = wx.Button(panel6, label="Shuffle")
        analytics_btn = wx.Button(panel6, label="Analytics")
        sak = wx.Button(panel6, label="sakshi")

        btn_sizer = wx.BoxSizer(wx.VERTICAL)
        for b in [
            add_btn, remove_btn, load_btn, save_btn,
            sort_title_btn, sort_artist_btn,
            sort_duration_btn, shuffle_btn, analytics_btn, sak
        ]:
            btn_sizer.Add(b, 0, wx.EXPAND | wx.ALL, 4)

        main_sizer = wx.BoxSizer(wx.HORIZONTAL)
        main_sizer.Add(listbox, 1, wx.EXPAND | wx.ALL, 8)
        main_sizer.Add(btn_sizer, 0, wx.ALL, 8)
        panel6.SetSizer(main_sizer)

        def sakshi(event):
            frame6.Destroy()
            intro_screen()

        add_btn.Bind(wx.EVT_BUTTON, on_add)
        remove_btn.Bind(wx.EVT_BUTTON, on_remove)
        save_btn.Bind(wx.EVT_BUTTON, on_save)
        load_btn.Bind(wx.EVT_BUTTON, on_load)
        sort_title_btn.Bind(wx.EVT_BUTTON, lambda e: sort_by("Title"))
        sort_artist_btn.Bind(wx.EVT_BUTTON, lambda e: sort_by("Artist"))
        sort_duration_btn.Bind(wx.EVT_BUTTON, lambda e: sort_by("Duration"))
        shuffle_btn.Bind(wx.EVT_BUTTON, on_shuffle)
        analytics_btn.Bind(wx.EVT_BUTTON, on_analytics)
        sak.Bind(wx.EVT_BUTTON, sakshi)

        
        frame6.Show()
    build_gui()
Shreya()
   
# YOUR IMAGE PATHS
# ------------------------------------------
IMG_INTRO = "C:/Users/ADMIN/Downloads/forest.png"
IMG_TASK1 = "C:/Users/ADMIN/Pictures/village.png"
IMG_TASK2 = "C:/Users/ADMIN/Pictures/task2.png"


# =====================================================
# INTRO SCREEN
# =====================================================
def intro_screen():

    frame = wx.Frame(None, title="Escape the Cursed Village - Intro", size=(900, 700))
    panel = wx.Panel(frame)

    bg_img = wx.Image(IMG_INTRO, wx.BITMAP_TYPE_ANY).Scale(900, 700)
    bg = wx.StaticBitmap(panel, bitmap=wx.Bitmap(bg_img), pos=(0, 0))
    bg.Lower()

    ui_h = 280
    ui_y = (700 - ui_h) // 2

    ui_panel = wx.Panel(panel, pos=(20, ui_y), size=(860, ui_h))
    ui_panel.SetBackgroundColour("white")

    story = wx.TextCtrl(
        ui_panel,
        size=(850, 200),
        pos=(5, 5),
        style=wx.TE_MULTILINE | wx.TE_READONLY | wx.BORDER_SIMPLE
    )

    font = wx.Font(11, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
    story.SetFont(font)

    full_text = """                                                        ESCAPE THE CURSED VILLAGE

You wake up at the edge of an abandoned village covered in fog.
The air is cold and silent, yet you feel something watching you.
A broken wooden sign reads:

"Leave before sunrise... or stay forever."

You will have limited health and there are 2 tasks ahead:

Good luck. Press start task1 to start the game.
"""
    story.SetValue(full_text)

    start_btn = wx.Button(ui_panel, label="start task-1", pos=(360, 220), size=(140, 40))

    def on_start(evt):
        frame.Destroy()
        open_task1()

    start_btn.Bind(wx.EVT_BUTTON, on_start)

    wx.CallAfter(ui_panel.Raise)
    wx.CallAfter(start_btn.Raise)

    frame.Show()


# =====================================================
# TASK 1
# =====================================================
def open_task1():

    global cb1, cb2, cb3, panel2

    frame1 = wx.Frame(None, title="Task 1", size=(900, 700))
    panel2 = wx.Panel(frame1)

    bg_img = wx.Image(IMG_TASK1, wx.BITMAP_TYPE_ANY).Scale(900, 700)
    bg = wx.StaticBitmap(panel2, bitmap=wx.Bitmap(bg_img), pos=(0, 0))
    bg.Lower()

    ui_h = 260
    ui_y = (650 - ui_h) // 2

    ui_panel = wx.Panel(panel2, pos=(20, ui_y), size=(460, ui_h))
    ui_panel.SetBackgroundColour("white")

    wx.StaticText(ui_panel, label="TASK - 1", pos=(180, 10))

    cb1 = wx.CheckBox(ui_panel, label="you will get a key1", pos=(40, 40))
    cb2 = wx.CheckBox(ui_panel, label="you will get a key2", pos=(40, 70))
    cb3 = wx.CheckBox(ui_panel, label="you will get a key3", pos=(40, 100))

    btn = wx.Button(ui_panel, label="HINT", pos=(200, 40))

    def hi_nt(event):
        wx.StaticText(ui_panel, label='* FIRST KEY IS ---> ROPE', pos=(40, 150))
        wx.StaticText(ui_panel, label='* SECOND KEY IS ---> TORCH', pos=(40, 170))
        wx.StaticText(ui_panel, label='* THIRD KEY IS ---> 84525', pos=(40, 190))

    btn.Bind(wx.EVT_BUTTON, hi_nt)

    cb1.Bind(wx.EVT_CHECKBOX, on_show)
    cb2.Bind(wx.EVT_CHECKBOX, on_show)
    cb3.Bind(wx.EVT_CHECKBOX, on_show)

    start2_btn = wx.Button(ui_panel, label="START TASK-2", pos=(150, 220))

    def to_task2(evt):
        frame1.Destroy()
        open_task2()

    start2_btn.Bind(wx.EVT_BUTTON, to_task2)

    wx.CallAfter(ui_panel.Raise)
    wx.CallAfter(btn.Raise)
    wx.CallAfter(start2_btn.Raise)

    frame1.Show()


# =====================================================
# CHECKBOX ANSWER LOGIC
# =====================================================
def on_show(event):

    if cb1.GetValue():
        cb2.SetValue(False)
        cb3.SetValue(False)
        text1 = wx.TextEntryDialog(
            panel2,
            "I can tie,pull,lift,and cope.I'am made of threads,but I am called a_______.",
            'key--1'
        )
        text1.ShowModal()

    if cb2.GetValue():
        cb1.SetValue(False)
        cb3.SetValue(False)
        text2 = wx.TextEntryDialog(
            panel2,
            "I chase away darkness but I'am not the sun.what am I?",
            'key--2'
        )
        text2.ShowModal()

    if cb3.GetValue():
        cb1.SetValue(False)
        cb2.SetValue(False)
        text3 = wx.TextEntryDialog(
            panel2,
            '245*345=? -->answer the question and get the key',
            'key--3'
        )
        text3.ShowModal()


# =====================================================
# TASK 2
# =====================================================
def open_task2():

    global panel1, health
    health = 100

    frame2 = wx.Frame(None,size=(1366,768))
    #frame2.ShowFullScreen(True)
    panel1 = wx.Panel(frame2)

    bg_img = wx.Image(IMG_TASK2, wx.BITMAP_TYPE_ANY).Scale(1366, 768)
    bg = wx.StaticBitmap(panel1, bitmap=wx.Bitmap(bg_img), pos=(0, 0))
    bg.Lower()

    ui_h = 280
    ui_y = (700 - ui_h) // 2

    ui_panel = wx.Panel(panel1, pos=(20, ui_y), size=(860, ui_h))
    ui_panel.SetBackgroundColour("white")

    story1 = wx.TextCtrl(
        ui_panel,
        size=(1366, 200),
        pos=(5, 5),
        style=wx.TE_MULTILINE | wx.TE_READONLY | wx.BORDER_SIMPLE
    )

    full_text1 = """You wake up at the edge of an abandoned village covered in fog.
The air is cold and silent, yet you feel something watching you.
A broken wooden sign reads:

"Leave before sunrise... or stay forever."

You will have limited health and there are 2 tasks ahead:

Good luck. Press start task1 to start the game.
"""
    story1.SetValue(full_text1)

    btn2 = wx.Button(ui_panel, label='SUB TASK1', pos=(10, 230))
    btn3 = wx.Button(ui_panel, label='SUB TASK2', pos=(150, 230))
    btn4 = wx.Button(ui_panel, label='SUB TASK3', pos=(290, 230))

    def subtask1(event):
        global health
        key1 = wx.TextEntryDialog(panel1, 'there is a trench ahead, to pass it you need to use key')
        key1.ShowModal()
        if key1.GetValue().lower() != 'rope':
            health -= 25

    def subtask2(event):
        global health
        key2 = wx.TextEntryDialog(panel1, 'there is a tunnel ahead, to pass it you need to use key')
        key2.ShowModal()
        if key2.GetValue().lower() != 'torch':
            health -= 25

    def subtask3(event):
        global health
        key3 = wx.TextEntryDialog(panel1, 'there is a door, you need to enter the password')
        key3.ShowModal()
        if key3.GetValue() != '84525':
            health -= 25

    btn2.Bind(wx.EVT_BUTTON, subtask1)
    btn3.Bind(wx.EVT_BUTTON, subtask2)
    btn4.Bind(wx.EVT_BUTTON, subtask3)

    sha = wx.Button(ui_panel, label='shravani', pos=(430, 230))

    def shra_vani(event):
        frame2.Destroy()
        shravani()

    sha.Bind(wx.EVT_BUTTON, shra_vani)
    wx.CallAfter(ui_panel.Raise)
    wx.CallAfter(btn2.Raise)
    wx.CallAfter(btn3.Raise)
    wx.CallAfter(btn4.Raise)

    wx.CallAfter(sha.Raise)


    frame2.Show()



# =====================================================
# SHRAVANI
# =====================================================
def shravani():

    


    movie_scripts={
        "titanic": """
    Jack: I am flying,Rose!
    Rose: Jack!
    Jack: Do you trust me?
    Rose: I trust you!
    Cal: What are you doing?
    Rose: Leave us alone cal!
    """,
        "inception":"""
    Cobb: We need to go deeper!
    Arthur: that was not part of the plan
    Aridance: What is happening?
    Cobb: Stay Calm!
    Eames: You must not be afraid to dream!
    """,
        "la la land":"""
    Mia: I love Jazz
    Sebastian: Do you really?
    Mia: Yes!
    Sebastian: Then let me show you something!
    Keith: Are u guys ready?
    """,
        "toy story":"""
    Woody: You are my fav deputy
    Buzz: I can fly!
    Woddy: You are a toy!
    Buzz: I will prove it
    Jessie: Oh my god, guys!
    """,
        "interstellar":"""
    Cooper: The crops are failing again! I gotta leave
    Murph: Then dont leave, stay here!
    Brand: Coop, trust in our mission
    Cooper: If theres a way to save people, its this one
    TARS: Docking sequence starting
    Brand: Hold steady! We're spinning
    Murph: Dad...I figured out the equation
    Cooper: I knew you would Murph!
    """
    }
#TO COUNT CHARACTER APPEARANCES
    def count_characters(script_text):
        names=re.findall(r"(\w+)\s*:", script_text)
        count_dict={}
        for name in names:
            count_dict[name]=count_dict.get(name,0)+1
        return count_dict

#GUI for count characters
  
    frame3=wx.Frame(None,title="Movie character counter",size=(500,400))
    panel3=wx.Panel(frame3)
    panel3.SetBackgroundColour("#D7ECFF")

    title=wx.StaticText(panel3,label="Movie character counter")
    font=title.GetFont()
    font.PointSize=20
    font=font.Bold()
    title.SetFont(font)

    checkboxes={}
    for movie in movie_scripts:
        cb=wx.CheckBox(panel3,label=movie.title())
        checkboxes[movie]=cb

    output_box = wx.TextCtrl(
        panel3, style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_WORDWRAP,
        size=(450, 200)
    )

    btn = wx.Button(panel3, label="Show Character Count")

    def on_click(event):
        output_box.SetValue("")
        selected_movies=[m for m, cb in checkboxes.items() if cb.GetValue()]

        for movie,cb in checkboxes.items():
            if cb.GetValue():
                selected_movies.append(movie)
                for movie in selected_movies:
                    script = movie_scripts[movie]
                    counts = count_characters(script)

                    output_box.AppendText(f"--- {movie.title()} ---\n")
                for name, count in counts.items():
                    output_box.AppendText(f"{name}: {count} times\n")
                    output_box.AppendText("\n")

        if not selected_movies:
            wx.MessageBox("Please select at least one movie!", "No Selection", wx.ICON_WARNING)
            '''        for movie in selected_movies:
                script = movie_scripts[movie]
                counts = count_characters(script)

                output_box.AppendText(f"--- {movie.title()} ---\n")
                for name, count in counts.items():
                    output_box.AppendText(f"{name}: {count} times\n")
                output_box.AppendText("\n")'''
        return output_box

    btn.Bind(wx.EVT_BUTTON, on_click)

    vbox = wx.BoxSizer(wx.VERTICAL)
    vbox.Add(title, 0, wx.ALL | wx.ALIGN_CENTER, 10)

# add checkboxes
    for cb in checkboxes.values():
        vbox.Add(cb, 0, wx.LEFT | wx.TOP, 10)

    vbox.Add(btn, 0, wx.ALL | wx.ALIGN_CENTER, 15)
    vbox.Add(output_box, 1, wx.ALL | wx.EXPAND, 10)

    panel3.SetSizer(vbox)

    frame3.Centre()
    frame3.Show()
app.MainLoop()
    







# =====================================================
# START APP
# =====================================================
#intro_screen()
#app.MainLoop()