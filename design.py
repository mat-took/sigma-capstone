# set game parameters
screen_width = 80

text_colour = '#008787'
colour1 = 'bold cyan'
colour2 = 'bold green'

# feel free to add your own riddles, these were made with genai
riddle_dict = {
    1: {
        "riddle": "What walks on four legs in the morning, two legs at noon, and three legs in the evening?",
        "answer": ["man", "person", "a person", "human", "a human", "humanity"]
    },
    2: {
        "riddle": "Two sisters: one gives birth to the other, and she, in turn, gives birth to the first. Give one of their names.",
        "answer": ["day", "night", "morning", "daytime", "nighttime"]
    },
    3: {
        "riddle": "I never was, yet always am to be. No one ever saw me, nor ever will. What am I?",
        "answer": ["tomorrow", "the future"]
    },
    4: {
        "riddle": "I have a mouth but never speak, a bed but never sleep, and I run but have no legs.",
        "answer": ["river", "a river", "rivers"]
    },
    5: {
        "riddle": "I have many tongues but cannot speak, many stories but cannot tell them. I am often bound but never in chains.",
        "answer": ["book", "a book", "books"]
    },
    6: {
        "riddle": "I am the devourer of all things: birds, beasts, trees, and flowers. I gnaw iron, bite steel, and grind hard stones to meal.",
        "answer": ["time", "the time"]
    },
    7: {
        "riddle": "I have a golden head and a golden tail, but no body.",
        "answer": ["gold coin", "a gold coin", "coin", "a coin"]
    },
    8: {
        "riddle": "I am the beginning of eternity, the end of time and space, the beginning of the end, and the end of every place.",
        "answer": ["e", "the letter e", "letter e"]
    },
    9: {
        "riddle": "The man who built it doesn't want it. The man who bought it doesn't need it. The old man who needs it doesn't know it.",
        "answer": ["coffin", "a coffin", "casket", "a casket"]
    },
    10: {
        "riddle": "I have no wings, but I fly. I have no eyes, but I cry.",
        "answer": ["cloud", "a cloud", "clouds"]
    },
    11: {
        "riddle": "I build castles, yet tear down mountains. I make some men blind, and others see.",
        "answer": ["sand", "the sand"]
    },
    12: {
        "riddle": "Bright as diamonds, loud as thunder. Never still, a thing of wonder.",
        "answer": ["waterfall", "a waterfall"]
    },
    13: {
        "riddle": "What is so fragile that even speaking its name breaks it?",
        "answer": ["silence"]
    },
    14: {
        "riddle": "Many have heard me, yet nobody has seen me. I won't speak back unless spoken to.",
        "answer": ["echo", "an echo"]
    },
    15: {
        "riddle": "What is black when you buy it, red when you use it, and white when you throw it away?",
        "answer": ["coal", "charcoal", "a piece of coal"]
    },
    16: {
        "riddle": "I have a thousand legs but cannot move. I have a long neck but no head. I am well acquainted with the floors of man. What am I?",
        "answer": ["broom", "a broom"]
    },
    17: {
        "riddle": "Feed me and I will live, give me a drink and I will die. What am I?",
        "answer": ["fire", "a fire", "flame", "flames"]
    },
    18: {
        "riddle": "What turns everything around without moving?",
        "answer": ["mirror", "a mirror"]
    },
    19: {
        "riddle": "What has two hands on its face but no arms?",
        "answer": ["clock", "a clock", "watch", "a watch"]
    },
    20: {
        "riddle": "What has cities but no houses, forests but no trees, and water but no fish?",
        "answer": ["map", "a map"]
    },
    21: {
        "riddle": "Thousands lay up gold within this golden house, but no man made it. Spears guard it, but no man wards it.",
        "answer": ["beehive", "a beehive", "hive", "a hive"]
    },
    22: {
        "riddle": "What binds two people yet touches only one?",
        "answer": ["wedding ring", "a wedding ring", "wedding band", "ring"]
    },

    23: {
        "riddle": "I am the middle of middle and also the end of end.",
        "answer": ["d", "the letter d", "letter d"]
    },
    24: {
        "riddle": "If you drop me, I am sure to crack. Smile at me, and I’ll always smile back.",
        "answer": ["mirror", "a mirror"]
    },
    25: {
        "riddle": "What is a room without doors and windows?",
        "answer": ["mushroom", "a mushroom"]
    }
}

# (!) UI Artwork


title_screen = r"""[bold magenta]  

▞▀▖   ▐  ▗ ▗▀▖      ▐      ▗▀▖ ▐  ▌      ▞▀▖   ▌  ▗       
▙▄▌▙▀▖▜▀ ▄ ▐  ▝▀▖▞▀▖▜▀  ▞▀▖▐   ▜▀ ▛▀▖▞▀▖ ▚▄ ▛▀▖▛▀▖▄ ▛▀▖▚▗▘
▌ ▌▌  ▐ ▖▐ ▜▀ ▞▀▌▌ ▖▐ ▖ ▌ ▌▜▀  ▐ ▖▌ ▌▛▀  ▖ ▌▙▄▘▌ ▌▐ ▌ ▌▗▚ 
▘ ▘▘   ▀ ▀▘▐  ▝▀▘▝▀  ▀  ▝▀ ▐    ▀ ▘ ▘▝▀▘ ▝▀ ▌  ▘ ▘▀▘▘ ▘▘ ▘
[/bold magenta][gold1]
                                        .---------.
                                       lwlwlwlwl/  \
                                      lwlwlwlwl/    )
                                     lwlwlwlwl/   .-\
                 A#                 lwlwlwlwl(   `--'{
                AV.##              lwlwlwlwl/'.      {
              AVAV.####           lwlwlwlwl|     -.  \
            AVAVAV:######         (lwlwlwlw(      .-'
          AVAVAVAV.########       |lwlwlwl \-  -'(
        AVAVAVAVAV:###########   lwlwlwlw   )   )|
      AVAVAVAVAVAV.#############lwlwlwlw   |     /
    AVAVAVAVAVAVAV:#############wlwlwlw    `     \-.
    `'`'`'`'`'`'`'`'`'`'`'`'`'`'                   '
     - -  _ `   .   :   -  - .      .  -    |       \
    _    ____     ..   __       ___    kOs  \     _.'
   wxwxwxwxwxwxwxwxwxwxwxwxwxwxwxwxwxwxwxwxwxl_.-'
[/gold1]"""

lose_text = r"""
[dark_orange3]
     )             (                    
  ( /(             )\ )                 
  )\())       (   (()/(             ( [/dark_orange3][orange3] 
 ((_)\  (    ))\   /(_))  (   (    ))\  
__ ((_) )\  /((_) (_))    )\  )\  /((_) [/orange3][gold1]
\ \ / /((_)(_))(  | |    ((_)((_)(_))   
 \ V // _ \| || | | |__ / _ \(_-</ -_)  
  |_| \___/ \_,_| |____|\___//__/\___|  [/gold1]
                                        
[bold red]The Sphinx has claimed another victim.[/bold red]
"""
