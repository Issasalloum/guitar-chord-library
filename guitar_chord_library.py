import time
print('guitar chord library')
print('-_____________________________________-')
opens=['Em','Am','C','G','D','E','A','Dm','A7','G7','B7']
barres=['Bm','F','F#m','B','Cm','G(barre)','Am(barre)']
while True:
  time.sleep(1)
  type=input('open chords / barre chords / Exit : ')
  if type == 'open chords':
    print('-_____________________________________-')
    for open in opens:
      print(open)
    print('-_____________________________________-')
    time.sleep(0.8)
    the_chord=input('what chord would you like to learn? ')  
    if the_chord == opens[0]:
      print('''Often the very first chord a guitarist learns. Using only two fingers while letting four open strings ring creates a rich, moody acoustic sound.
  
  Finger Positions:
  Middle finger (2) on the 5th string (A (La)), 2nd fret
  Ring finger (3) on the 4th string (D (Re)), 2nd fret
  Open Strings: 6th (E (Mi)), 3rd (G (Sol)), 2nd (B (Si)), 1st (e (Mi))
  Muted Strings: None — strum all 6 strings''')
  
    elif the_chord==opens[1]:
      print('''A warm, expressive minor chord that shifts the Em finger shape one string toward the floor and adds your index finger on the 2nd string.
  
  Finger Positions:
  Index finger (1) on the 2nd string (B (Si)), 1st fret
  Middle finger (2) on the 4th string (D (Re)), 2nd fret
  Ring finger (3) on the 3rd string (G (Sol)), 2nd fret
  Open Strings: 5th (A (La)) and 1st (e (Mi))
  Muted Strings: 6th string (Low E (Mi)) — start your strum from the 5th string''')
  
    elif the_chord==opens[2]:
      print('''Bright, balanced, and foundational. C Major stretches diagonally across three frets and builds finger independence early.
  
  Finger Positions:
  Index finger (1) on the 2nd string (B (Si)), 1st fret
  Middle finger (2) on the 4th string (D (Re)), 2nd fret
  Ring finger (3) on the 5th string (A (La)), 3rd fret
  Open Strings: 3rd (G (Sol)) and 1st (e (Mi))
  Muted Strings: 6th string (Low E (Mi)) — aim your strum from the 5th string''')
    elif the_chord==opens[3]:
      print('''Open, resonant, and joyful. G Major spans all six strings and anchors thousands of acoustic songs.
  
  Finger Positions:
  Index finger (1) on the 5th string (A (La)), 2nd fret
  Middle finger (2) on the 6th string (E (Mi)), 3rd fret
  Ring finger (3) on the 1st string (e (Mi)), 3rd fret
  Open Strings: 4th (D (Re)), 3rd (G (Sol)), 2nd (B (Si))
  Muted Strings: None — strum all 6 strings''')
    elif the_chord==opens[4]:
      print('''Crisp, shimmering, and focused on the top four treble strings. Its compact triangle shape sits neatly around frets 2 and 3.
  
  Finger Positions:
  Index finger (1) on the 3rd string (G (Sol)), 2nd fret
  Middle finger (2) on the 1st string (e (Mi)), 2nd fret
  Ring finger (3) on the 2nd string (B (Si)), 3rd fret
  Open Strings: 4th string (D (Re)) serves as the bass root
  Muted Strings: 6th (E (Mi)) and 5th (A (La)) — strum only the bottom four strings''')
    elif the_chord==opens[5]:
      print('''Full-bodied and bold across all six strings. Adding just your index finger to Em transforms the mood from dark to bright.
  
  Finger Positions:
  Index finger (1) on the 3rd string (G (Sol)), 1st fret
  Middle finger (2) on the 5th string (A (La)), 2nd fret
  Ring finger (3) on the 4th string (D (Re)), 2nd fret
  Open Strings: 6th (E (Mi)), 2nd (B (Si)), 1st (e (Mi))
  Muted Strings: None — strum all 6 strings''')
    elif the_chord==opens[6]:
      print('''Bright and driving. Three fingers tuck tightly side-by-side inside the 2nd fret, teaching compact hand alignment.
  
  Finger Positions:
  Index finger (1) on the 4th string (D (Re)), 2nd fret
  Middle finger (2) on the 3rd string (G (Sol)), 2nd fret
  Ring finger (3) on the 2nd string (B (Si)), 2nd fret
  Open Strings: 5th (A (La)) and 1st (e (Mi))
  Muted Strings: 6th string (Low E (Mi)) — strum from the 5th string down''')
    elif the_chord==opens[7]:
      print('''Poignant and lyrical. Frequently heard in classical guitar etudes and expressive acoustic fingerstyle pieces.
  
  Finger Positions:
  Index finger (1) on the 1st string (e (Mi)), 1st fret
  Middle finger (2) on the 3rd string (G (Sol)), 2nd fret
  Ring finger (3) on the 2nd string (B (Si)), 3rd fret
  Open Strings: 4th string (D (Re))
  Muted Strings: 6th (E (Mi)) and 5th (A (La)) — strum from the 4th string down''')
    elif the_chord==opens[8]:
      print('''Warm, bluesy, and spacious. Requires only two fingers while the open 3rd string (G (Sol)) adds classic seventh color.
  
  Finger Positions:
  Index finger (1) on the 4th string (D (Re)), 2nd fret
  Middle finger (2) on the 2nd string (B (Si)), 2nd fret
  Open Strings: 5th (A (La)), 3rd (G (Sol)), 1st (e (Mi))
  Muted Strings: 6th string (Low E (Mi))''')
    elif the_chord==opens[9]:
      print('''Bright dominant tension chord that creates an unmistakable pull back to C Major.
  
  Finger Positions:
  Index finger (1) on the 1st string (e (Mi)), 1st fret
  Middle finger (2) on the 5th string (A (La)), 2nd fret
  Ring finger (3) on the 6th string (E (Mi)), 3rd fret
  Open Strings: 4th (D (Re)), 3rd (G (Sol)), 2nd (B (Si))
  Muted Strings: None — strum all 6 strings''')
    elif the_chord==opens[10]:
      print('''The essential open dominant chord for keys of E Minor and E Major, rich with classical Baroque character.
  
  Finger Positions:
  Index finger (1) on the 4th string (D (Re)), 1st fret
  Middle finger (2) on the 5th string (A (La)), 2nd fret
  Ring finger (3) on the 3rd string (G (Sol)), 2nd fret
  Pinky finger (4) on the 1st string (e (Mi)), 2nd fret
  Open Strings: 2nd string (B (Si))
  Muted Strings: 6th string (Low E (Mi)) — play bass from the 5th string''')
    else:
      print('''this chord is not available yet...
      it will be here soon...''')
        
  elif type=='barre chords':
    print('-_____________________________________-')
    for barre in barres:
      print(barre)
    print('-_____________________________________-')  
    the_barre_chord=input('what chord would you like to learn? ')  
    if the_barre_chord==barres[0]:
      print('''A foundational 2nd-fret barre chord frequently encountered in G Major acoustic songs and Romantic classical studies.
  
  Finger Positions:
  Index finger (1) barres strings 5 down to 1 across the 2nd fret
  Middle finger (2) on the 2nd string (B (Si)), 3rd fret
  Ring finger (3) on the 4th string (D (Re)), 4th fret
  Pinky finger (4) on the 3rd string (G (Sol)), 4th fret
  Open Strings: None (barre chord)
  Muted Strings: 6th string (Low E (Mi))''')
    elif the_barre_chord==barres[1]:
      print('''The classic 1st-fret full barre chord, essential for Andalusian progressions and Spanish classical guitar repertoire.
  
  Finger Positions:
  Index finger (1) barres all 6 strings at the 1st fret
  Middle finger (2) on the 3rd string (G (Sol)), 2nd fret
  Ring finger (3) on the 5th string (A (La)), 3rd fret
  Pinky finger (4) on the 4th string (D (Re)), 3rd fret
  Open Strings: None (full barre chord)
  Muted Strings: None — all 6 strings sound
  ''')
    elif the_barre_chord==barres[2]:
      print('''A resonant 2nd-fret barre chord central to classical studies and acoustic arrangements in A Major and D Major.
  
  Finger Positions:
  Index finger (1) barres all 6 strings at the 2nd fret
  Ring finger (3) on the 5th string (A (La)), 4th fret
  Pinky finger (4) on the 4th string (D (Re)), 4th fret
  Open Strings: None (full barre chord)
  Muted Strings: None — all 6 strings sound''')
    elif the_barre_chord==barres[3]:
      print('''Standard movable A-shape Major barre chord anchored at the 2nd fret—essential in keys of E and F#m.
  
  Finger Positions:
  Index finger (1) barres strings 5 down to 1 across the 2nd fret
  Middle (2), Ring (3), and Pinky (4) on strings 4, 3, and 2 at Fret 4
  Open Strings: None (barre chord)
  Muted Strings: 6th string (Low E (Mi))''')
    elif the_barre_chord==barres[4]:
      print('''The movable Am-shape minor barre chord positioned at the 3rd fret—wider fret spacing here actually feels easier than F Major!
  
  Finger Positions:
  Index finger (1) barres strings 5 down to 1 at the 3rd fret
  Middle finger (2) on the 2nd string (B (Si)), 4th fret
  Ring finger (3) on the 4th string (D (Re)), 5th fret
  Pinky finger (4) on the 3rd string (G (Sol)), 5th fret
  Open Strings: None (barre chord)
  Muted Strings: 6th string (Low E (Mi))''')
    elif the_barre_chord==barres[5]:
      print('''Full 6-string E-shape Major barre chord at the 3rd fret—the punchier, tighter upper-neck sibling to open G Major.
  
  Finger Positions:
  Index finger (1) barres all 6 strings at the 3rd fret
  Middle finger (2) on the 3rd string (G (Sol)), 4th fret
  Ring finger (3) on the 5th string (A (La)), 5th fret
  Pinky finger (4) on the 4th string (D (Re)), 5th fret
  Open Strings: None (movable barre chord)
  Muted Strings: None — all 6 strings sound''')
    elif the_barre_chord==barres[6]:
      print('''Full 6-string Em-shape minor barre chord at the 5th fret—great for crisp rhythmic muting and bright melodic voicings.
  
  Finger Positions:
  Index finger (1) barres all 6 strings across the 5th fret
  Ring finger (3) on the 5th string (A (La)), 7th fret
  Pinky finger (4) on the 4th string (D (Re)), 7th fret
  Open Strings: None (movable barre chord)
  Muted Strings: None — all 6 strings sound''')
    else:
      print('''this chord is not available!
      but it will be here soon...''')
  elif type=='Exit' or type=='exit':
    print('welcom!')
    print('-_____________________________________-')
    break
    
  else:
    print('invalid choice!')
  
  time.sleep(1)
  print('-_____________________________________-')  
  print('for more informations.... ')
  print('visit our website: fretwise-guitar.pages.dev')
  print('-_____________________________________-')