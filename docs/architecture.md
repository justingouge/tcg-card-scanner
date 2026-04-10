# System Architecture

This document describes the architecture of the TCG Vision recognition pipeline.

## High Level Pipeline

Image Input
↓
Card Detection Model
↓
Card Cropping
↓
Game Identification
↓
OCR Extraction
↓
Card Database Lookup
↓
Rarity Classification
↓
Condition Classification
↓
Inventory Update

---

## Card Detection

The system first detects trading cards within an image using an object detection model.

Model:
YOLO

Input:
Image containing multiple cards

Output:
Bounding boxes for each detected card

Example:

```
image
 ├ card_1_bbox
 ├ card_2_bbox
 └ card_3_bbox
```

Each bounding box is cropped and passed to the recognition pipeline.

---

## Game Classification

Different trading card games use different layouts and identifier formats.

A game classifier determines which recognition logic should be used.

Supported games (initial target):

* Yu-Gi-Oh
* Pokémon
* Magic: The Gathering

---

## OCR Identification

After identifying the game, OCR extracts text from specific regions of the card.

Examples:

Yu-Gi-Oh

* Set code
* Card ID

Pokémon

* Set code
* Card number

Magic

* Collector number

This data is used to query external card databases.

---

## External Database Lookup

The extracted identifiers are matched with card metadata from external APIs.

Examples:

* card name
* rarity
* set
* artwork
* release information

---

## Rarity Classification

Some cards share identical identifiers but differ by rarity or print variation.

A CNN classifier determines the rarity class based on visual characteristics.

Examples:

Yu-Gi-Oh rarities

* Ultra Rare
* Secret Rare
* Starlight Rare

---

## Condition Classification

The condition classifier estimates the physical state of the card.

Target classes:

* Near Mint
* Light Play
* Moderate Play
* Heavy Play
* Damaged

Features evaluated include:

* edge wear
* corner damage
* scratches
* creases

---

## Inventory Integration

Once the card is identified, the system creates or updates inventory records.

Stored fields include:

* card ID
* rarity
* condition
* quantity

---

## Future Architecture Improvements

Planned enhancements include:

* video frame scanning
* semantic image embeddings for alt-art detection
* multi-store inventory syncing
* cloud inference deployment
