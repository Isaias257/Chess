# openings_library.py
# This file contains the dictionary of all chess opening lines for the trainer.

OPENING_FAMILIES = {
    "King's Pawn Openings (1. e4)": {
        "Ruy Lopez": {
            "Morphy Defense": [
                'e2e4', 'e7e5', 'g1f3', 'b8c6', 'f1b5', 'a7a6', 'b5a4', 'g8f6',
                'e1g1', 'f8e7', 'f1e1', 'b7b5', 'a4b3', 'd7d6', 'c2c3', 'e8g8',
                'h2h3', 'b8a5', 'b3c2', 'c7c5' # 20 ply
            ]
        },
        "Italian Game": {
            "Giuoco Piano (Main Line)": [
                'e2e4', 'e7e5', 'g1f3', 'b8c6', 'f1c4', 'f8c5', 'c2c3', 'g8f6',
                'd2d3', 'd7d6', 'e1g1', 'e8g8', 'f1e1', 'a7a6', 'h2h3', 'h7h6',
                'b1d2', 'f8e8' # 18 ply
            ],
            "Evans Gambit": [
                'e2e4', 'e7e5', 'g1f3', 'b8c6', 'f1c4', 'f8c5', 'b2b4', 'c5b4',
                'c2c3', 'b4a5', 'd2d4', 'd7d6', 'd1b3', 'd8d7', 'd4e5', 'd6e5' # 16 ply
            ]
        },
        "Sicilian Defense": {
            "Najdorf Variation (English Attack)": [
                'e2e4', 'c7c5', 'g1f3', 'd7d6', 'd2d4', 'c5d4', 'f3d4', 'g8f6',
                'b1c3', 'a7a6', 'c1e3', 'e7e6', 'g2g4', 'h7h6', 'f2f3', 'b8c6',
                'd1d2', 'f8e7', 'e1c1' # 19 ply
            ],
            "Classical Variation (Richter-Rauzer)": [
                'e2e4', 'c7c5', 'g1f3', 'd7d6', 'd2d4', 'c5d4', 'f3d4', 'g8f6',
                'b1c3', 'b8c6', 'c1g5', 'e7e6', 'd1d2', 'a7a6', 'e1c1', 'f8e7',
                'f2f4', 'e8g8' # 18 ply
            ],
            "Dragon Variation (Yugoslav Attack)": [
                'e2e4', 'c7c5', 'g1f3', 'd7d6', 'd2d4', 'c5d4', 'f3d4', 'g8f6',
                'b1c3', 'g7g6', 'c1e3', 'f8g7', 'f2f3', 'e8g8', 'd1d2', 'b8c6',
                'f1c4', 'c8d7', 'e1c1', 'a8c8' # 18 ply
            ]
        },
        "French Defense": {
            "Advance Variation": [
                'e2e4', 'e7e6', 'd2d4', 'd7d5', 'e2e5', 'c7c5', 'c2c3', 'b8c6',
                'g1f3', 'd8b6', 'a2a3', 'c5c4', 'b1d2', 'c8d7', 'g2g3', 'c6a5' # 16 ply
            ],
            "Tarrasch Variation": [
                'e2e4', 'e7e6', 'd2d4', 'd7d5', 'b1d2', 'g8f6', 'e5d5', 'e6d5',
                'f1d3', 'c7c5', 'd4c5', 'f8c5', 'g1f3', 'e8g8', 'e1g1', 'b8c6' # 16 ply
            ]
        },
        "Caro-Kann Defense": {
            "Classical Variation": [
                'e2e4', 'c7c6', 'd2d4', 'd7d5', 'b1c3', 'd5e4', 'c3e4', 'c8f5',
                'e4g3', 'f5g6', 'h2h4', 'h7h6', 'g1f3', 'b8d7', 'h4h5', 'g6h7',
                'f1d3', 'h7d3', 'd1d3', 'e7e6' # 20 ply
            ]
        },
        "Other King's Pawn": {
            "Scotch Game": [
                'e2e4', 'e7e5', 'g1f3', 'b8c6', 'd2d4', 'e5d4', 'f3d4', 'g8f6',
                'd4c6', 'b7c6', 'e4e5', 'd8e7', 'd1e2', 'f6d5', 'c2c4' # 15 ply
            ],
            "Philidor Defense": [
                'e2e4', 'e7e5', 'g1f3', 'd7d6', 'd2d4', 'e5d4', 'f3d4', 'g8f6',
                'b1c3', 'f8e7', 'f1c4', 'e8g8', 'e1g1', 'c7c6', 'a2a4' # 15 ply
            ]
        }
    },
    "Queen's Pawn Openings (1. d4)": {
        "Queen's Gambit Declined (QGD)": {
            "Orthodox Defense": [
                'd2d4', 'd7d5', 'c2c4', 'e7e6', 'b1c3', 'g8f6', 'c1g5', 'f8e7',
                'e2e3', 'e8g8', 'g1f3', 'b8d7', 'a1c1', 'c7c6', 'd1c2', 'a7a6',
                'c4d5', 'e6d5', 'f1d3', 'f8e8' # 20 ply
            ],
            "Lasker Variation": [
                'd2d4', 'd7d5', 'c2c4', 'e7e6', 'b1c3', 'g8f6', 'c1g5', 'f8e7',
                'e2e3', 'e8g8', 'g1f3', 'h7h6', 'g5h4', 'f6e4', 'h4e7', 'd8e7',
                'c4d5', 'e4c3', 'b2c3' # 19 ply
            ],
            "Tarrasch Defense": [
                'd2d4', 'd7d5', 'c2c4', 'e7e6', 'b1c3', 'c7c5', 'c4d5', 'e6d5',
                'g1f3', 'b8c6', 'g2g3', 'g8f6', 'f1g2', 'f8e7', 'e1g1', 'e8g8' # 16 ply
            ]
        },
        "Queen's Gambit Accepted (QGA)": {
            "Main Line": [
                'd2d4', 'd7d5', 'c2c4', 'd5c4', 'e2e4', 'g8f6', 'e4e5', 'f6d5',
                'f1c4', 'b8c6', 'g1e2', 'c8f5', 'a2a3', 'e7e6' # 14 ply
            ]
        },
        "King's Indian Defense (KID)": {
            "Classical (Mar del Plata)": [
                'd2d4', 'g8f6', 'c2c4', 'g7g6', 'b1c3', 'f8g7', 'e2e4', 'd7d6',
                'g1f3', 'e8g8', 'f1e2', 'e7e5', 'e1g1', 'b8c6', 'd4d5', 'c6e7',
                'g1e1', 'f6d7' # 18 ply
            ],
            "Fianchetto Variation": [
                'd2d4', 'g8f6', 'c2c4', 'g7g6', 'g2g3', 'f8g7', 'f1g2', 'e8g8',
                'b1c3', 'd7d6', 'g1f3', 'b8c6', 'e1g1', 'a7a6', 'h2h3', 'a8b8' # 16 ply
            ]
        },
        "Nimzo-Indian Defense": {
            "Classical Variation": [
                'd2d4', 'g8f6', 'c2c4', 'e7e6', 'b1c3', 'f8b4',
                'd1c2', 'c7c5', 'd4c5', 'e8g8', 'a2a3', 'b4c5',
                'g1f3', 'b7b6', 'c1g5', 'c8b7' # 16 ply
            ]
        },
        "Grünfeld Defense": {
            "Exchange Variation": [
                'd2d4', 'g8f6', 'c2c4', 'g7g6', 'b1c3', 'd7d5', 'c4d5', 'f6d5',
                'e2e4', 'd5c3', 'b2c3', 'f8g7', 'f1c4', 'c7c5', 'g1e2', 'c5d4' # 14 ply
            ]
        }
    },
    "Flank & Other Openings": {
        "English Opening": {
            "Symmetrical": [
                'c2c4', 'c7c5', 'b1c3', 'b8c6', 'g2g3', 'g7g6', 'f1g2', 'f8g7',
                'g1f3', 'g8f6', 'e1g1', 'e8g8', 'd2d4', 'c5d4', 'f3d4', 'c6d4',
                'd1d4', 'd7d6' # 18 ply
            ],
            "Reversed Sicilian": [
                'c2c4', 'e7e5', 'b1c3', 'g8f6', 'g2g3', 'd7d5', 'c4d5', 'f6d5',
                'f1g2', 'd5b6', 'g1f3', 'b8c6', 'e1g1', 'f8e7' # 14 ply
            ]
        },
        "Réti Opening": {
            "Main Line": [
                'g1f3', 'd7d5', 'c2c4', 'd5c4', 'e2e3', 'c8f5', 'f1c4', 'e7e6',
                'd1b3', 'b8c6', 'b3b7', 'c6b4', 'c4b5', 'c7c6' # 14 ply
            ]
        }
    }
}