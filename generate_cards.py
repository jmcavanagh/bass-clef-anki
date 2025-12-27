#!/usr/bin/env python3
"""
Generate CSV file for Anki bass clef note cards with key signatures.
"""

import csv

# MIDI note numbers to note names
def midi_to_note_name(midi_number):
    notes = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    octave = (midi_number // 12) - 1
    note = notes[midi_number % 12]
    return f"{note}{octave}"

# Calculate staff position for bass clef
def get_staff_position(note_name, midi_number):
    """
    Calculate Y position on staff for bass clef.
    Staff lines are at: 60 (A3), 75 (F3), 90 (D3), 105 (B2), 120 (G2)
    Each line/space is 7.5 pixels apart
    """
    # Get the note letter (without accidental) and octave
    note_letter = note_name[0]
    octave = int(note_name[-1])
    
    # Direct mapping for bass clef positions
    # Staff lines: A3=60, F3=75, D3=90, B2=105, G2=120
    # Spaces and ledger lines follow 7.5px increments
    note_positions = {
        'G4': 15.0, 'F4': 22.5, 'E4': 30.0, 'D4': 37.5,
        'C4': 45.0, 'B3': 52.5, 
        'A3': 60.0,   # Top line
        'G3': 67.5,   # Space
        'F3': 75.0,   # 2nd line
        'E3': 82.5,   # Space
        'D3': 90.0,   # Middle line
        'C3': 97.5,   # Space
        'B2': 105.0,  # 4th line
        'A2': 112.5,  # Space
        'G2': 120.0,  # Bottom line
        'F2': 127.5,  # Space below
        'E2': 135.0,  # Ledger line
        'D2': 142.5,  # Space
        'C2': 150.0   # Ledger line
    }
    
    # Create the key (e.g., "F2", "G3")
    key = f"{note_letter}{octave}"
    
    if key in note_positions:
        return note_positions[key]
    
    # Fallback: calculate based on A3=60 reference
    # MIDI A3 = 57
    return 60.0 + (57 - midi_number) * 1.875

# Key signature information
# For each key, list which notes are altered
KEY_SIGNATURES = {
    'C_major': {
        'sharps': 0, 
        'flats': 0, 
        'name': 'C Major',
        'alterations': {}  # No alterations in C major
    },
    'G_major': {
        'sharps': 1, 
        'flats': 0, 
        'name': 'G Major',
        'alterations': {'F': 1}  # F#
    },
    'D_major': {
        'sharps': 2, 
        'flats': 0, 
        'name': 'D Major',
        'alterations': {'F': 1, 'C': 1}  # F#, C#
    },
    'A_major': {
        'sharps': 3, 
        'flats': 0, 
        'name': 'A Major',
        'alterations': {'F': 1, 'C': 1, 'G': 1}  # F#, C#, G#
    },
    'F_major': {
        'sharps': 0, 
        'flats': 1, 
        'name': 'F Major',
        'alterations': {'B': -1}  # Bb
    },
    'Bb_major': {
        'sharps': 0, 
        'flats': 2, 
        'name': 'Bb Major',
        'alterations': {'B': -1, 'E': -1}  # Bb, Eb
    },
    'Eb_major': {
        'sharps': 0, 
        'flats': 3, 
        'name': 'Eb Major',
        'alterations': {'B': -1, 'E': -1, 'A': -1}  # Bb, Eb, Ab
    },
}

# Generate cards
def generate_cards():
    cards = []
    
    # Bass clef range: E2 (MIDI 40) to G4 (MIDI 67)
    # Only natural notes (no sharps/flats)
    natural_notes = [0, 2, 4, 5, 7, 9, 11]  # C, D, E, F, G, A, B
    note_names = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
    
    start_midi = 40  # E2
    end_midi = 67    # G4
    
    # For each key signature
    for key_id, key_info in KEY_SIGNATURES.items():
        alterations = key_info['alterations']
        
        # For each note in the range
        for midi_num in range(start_midi, end_midi + 1):
            base_note_name = midi_to_note_name(midi_num)
            
            # Only include natural notes (no sharps/flats in the base)
            if midi_num % 12 in natural_notes:
                # Get the note letter (e.g., 'F' from 'F3')
                note_letter = base_note_name[0]
                
                # Apply key signature alteration if applicable
                actual_midi = midi_num
                if note_letter in alterations:
                    actual_midi = midi_num + alterations[note_letter]
                
                # Staff position is based on the written note (before alteration)
                staff_pos = get_staff_position(base_note_name, midi_num)
                
                cards.append({
                    'NoteName': base_note_name,  # Written note (e.g., "F3")
                    'NoteNumber': actual_midi,    # Actual MIDI with key sig applied (e.g., F# = 54)
                    'StaffPosition': staff_pos,
                    'KeySharps': key_info['sharps'],
                    'KeyFlats': key_info['flats'],
                    'KeyName': key_info['name']
                })
    
    return cards

# Write to CSV
def write_csv(cards, filename='bass_clef_cards.csv'):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['NoteName', 'NoteNumber', 'StaffPosition', 'KeySharps', 'KeyFlats', 'KeyName'])
        writer.writeheader()
        writer.writerows(cards)
    print(f"Generated {len(cards)} cards in {filename}")

if __name__ == '__main__':
    cards = generate_cards()
    write_csv(cards)
    
    # Print statistics
    print("\nCards by key signature:")
    key_counts = {}
    for card in cards:
        key = card['KeyName']
        key_counts[key] = key_counts.get(key, 0) + 1
    
    for key, count in sorted(key_counts.items()):
        print(f"  {key}: {count} cards")
    
    print("\nFirst 3 cards:")
    for card in cards[:3]:
        print(f"  {card['NoteName']:5s} - {card['KeyName']:10s} - MIDI {card['NoteNumber']:2d} - Y={card['StaffPosition']:6.2f}")
    
    print("\nLast 3 cards:")
    for card in cards[-3:]:
        print(f"  {card['NoteName']:5s} - {card['KeyName']:10s} - MIDI {card['NoteNumber']:2d} - Y={card['StaffPosition']:6.2f}")
