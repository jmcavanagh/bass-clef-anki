# Bass Clef Anki Deck

An interactive Anki deck for learning bass clef notes with a clickable piano keyboard and key signatures.

## Features

- All natural bass clef notes (E2 to G4) 
- Seven key signatures:
  - **Sharps**: C Major, G Major (1♯), D Major (2♯), A Major (3♯)
  - **Flats**: F Major (1♭), B♭ Major (2♭), E♭ Major (3♭)
- 119 total cards (17 notes × 7 keys)
- 3-octave interactive piano keyboard
- Visual feedback showing correct/incorrect answers
- Proper key signature display on staff
- No labeled keys - learn to recognize signatures!

## Setup Instructions

### 1. Create a New Note Type in Anki

1. Open Anki
2. Click **Tools** → **Manage Note Types**
3. Click **Add**
4. Select **Add: Basic** and name it "Bass Clef Note"
5. Click **OK**

### 2. Add Fields

1. Select your new "Bass Clef Note" note type
2. Click **Fields...**
3. Add the following fields (in order):
   - `NoteName` (e.g., "C3", "F2", "B4")
   - `NoteNumber` (MIDI number, e.g., "48")
   - `StaffPosition` (Y coordinate, e.g., "90.0")
   - `KeySharps` (number of sharps: 0-7)
   - `KeyFlats` (number of flats: 0-7)
   - `KeyName` (e.g., "C Major", "G Major", "F Major")
4. Click **Save**

### 3. Configure Card Templates

1. Click **Cards...** for your note type
2. Replace the **Front Template** with the contents of `front_template.html`
3. Replace the **Back Template** with the contents of `back_template.html`
4. Replace the **Styling** with the contents of `styling.css`
5. Click **Save**

### 4. Import the Cards

1. In Anki, click **File** → **Import**
2. Select the `bass_clef_cards.csv` file
3. Set the following import options:
   - **Type:** Bass Clef Note
   - **Deck:** Choose or create a new deck (e.g., "Bass Clef Practice")
   - **Field mapping:** Make sure the columns map correctly:
     - Column 1 → NoteName
     - Column 2 → NoteNumber
     - Column 3 → StaffPosition
     - Column 4 → KeySharps
     - Column 5 → KeyFlats
     - Column 6 → KeyName
   - Check **Allow HTML in fields**
4. Click **Import**

### 5. Start Practicing!

You should now have 119 cards imported. Each card will show:
- A bass clef staff with key signature (sharps or flats)
- A note on the staff
- A 3-octave piano keyboard

**How to use:**
1. Look at the key signature to know which key you're in
2. Click on the piano key you think matches the note
3. The key will turn green when selected
4. Click "Show Answer" to check your response
5. If correct, the key stays green with a ✓
6. If incorrect, your selected key turns red and the correct key turns green

## Files

- `bass_clef_cards.csv` - All 119 note cards (natural notes in 7 keys)
- `front_template.html` - Front of card template (question side)
- `back_template.html` - Back of card template (answer side)
- `styling.css` - CSS styling for the cards
- `generate_cards.py` - Python script to regenerate the CSV if needed
- `card_template.html` - Standalone HTML demo (for testing outside Anki)

## Notes

- The deck includes only natural notes (C, D, E, F, G, A, B) - no accidentals
- Key signatures are drawn in standard positions on the bass clef staff
- Staff positions are calculated automatically based on MIDI note numbers
- Includes keys up to 3 sharps and 3 flats
- You can add more key signatures (up to 7♯/7♭) by editing `generate_cards.py` and re-running it

## Customization

### To add more key signatures (4-7 sharps/flats):
1. Edit `generate_cards.py` and add entries to `KEY_SIGNATURES` dictionary:
```python
# Example: Adding E Major (4 sharps)
'E_major': {
    'sharps': 4, 
    'flats': 0, 
    'name': 'E Major',
    'alterations': {'F': 1, 'C': 1, 'G': 1, 'D': 1}  # F#, C#, G#, D#
}
```
2. Run the script: `python3 generate_cards.py`
3. Re-import the updated CSV into Anki

### To modify the note range:
1. Edit `start_midi` and `end_midi` in `generate_cards.py`
2. Run and re-import

## How It Works

The cards use a clever trick to maintain your selection between the front and back:

**The Challenge:** Anki's `{{FrontSide}}` re-renders the template from scratch, losing JavaScript state.

**The Solution:** We store your selection in `window.userSelectedNote`, which persists because Anki doesn't reload the entire page when showing the answer - it just updates part of the DOM!

## Troubleshooting

**Piano keyboard doesn't appear:**
- Make sure "Allow HTML in fields" is checked in import settings
- Check that JavaScript is enabled in Anki (it should be by default)
- Try closing and reopening Anki

**Notes appear in wrong position:**
- Verify the StaffPosition values are importing as numbers, not text
- Check the field mapping during import

**Selection not persisting (always says "didn't select a key"):**
- This might happen on some mobile Anki versions
- Works reliably on Anki Desktop

**Red/green highlighting not working:**
- Make sure you've updated BOTH the Front Template and Back Template
- Check that the Styling section is also updated

Enjoy practicing your bass clef reading!

