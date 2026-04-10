# TCG Vision — Automated Trading Card Inventory System

TCG Vision is an AI-powered system that automatically scans trading cards from images or video and converts them into structured inventory data for online stores.

The goal is to eliminate the manual process of entering thousands of trading cards into store databases by using computer vision and machine learning to recognize cards, determine their rarity and condition, and update store inventory automatically.

## Key Features

• Detect multiple trading cards from a single image
• Identify the trading card game (Yu-Gi-Oh, Pokémon, Magic, etc.)
• Extract card identifiers using OCR
• Query external card databases for metadata
• Classify rarity variations
• Estimate card condition (Near Mint, Light Play, etc.)
• Automatically update store inventory
• Highlight cards that require manual verification

## Example Use Case

A card shop employee takes a photo of a table containing dozens of trading cards.
The system automatically:

1. Detects each card in the image
2. Crops individual card images
3. Identifies the game
4. Reads the card set code or ID
5. Looks up the card in an external database
6. Determines rarity
7. Estimates condition
8. Adds the card to the store's inventory system

This reduces inventory processing time from hours to minutes.

## Technology Stack

Backend

* Python
* FastAPI
* SQLAlchemy
* OpenCV

Machine Learning

* YOLO (card detection)
* CNN classifiers (rarity / condition)
* OCR (text extraction)

Frontend

* React
* TypeScript

Infrastructure (planned)

* AWS
* S3 (image storage)
* GPU inference service

## Development Roadmap

Phase 1 — Core System

* Card detection model
* OCR card identification
* External card database lookup
* Basic inventory creation

Phase 2 — Recognition Improvements

* Game classifier
* Rarity classification
* Alt-art detection

Phase 3 — Advanced Features

* Condition estimation
* Video scanning
* Sleeve/glare robustness
* Semantic similarity search

## Target Users

• Trading card stores
• Online card sellers
• Marketplace inventory managers

The system is designed to integrate with existing e-commerce platforms and inventory management systems.

