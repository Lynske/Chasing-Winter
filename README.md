# Chasing Winter

This repository contains the Ren’Py project source and its voice and image assets.

## Clone and restore

Install Git LFS before cloning. Then run:

    git lfs install
    git clone https://github.com/Lynske/Chasing-Winter.git
    cd Chasing-Winter
    python tools/restore_upload_assets.py

Most Opus and WebP assets are stored with Git LFS. A small set of larger audio files is stored as Base64 parts under upload_chunks/. The restoration script reconstructs the original files and checks their byte size and SHA-256. The script uses only the Python standard library.
