# HiddenJPG
- Simple script that help you to hide your secret file from others via JPG ;)
- Warning any photo editor can ruine your whole secret file even delete it as useless data be careful when sending it via messanger, a lot of them enhancing quality or changing their format like WhatsApp, to avoid them try to send jpg as a document file.
# Usage
Inserting your secret file:
```
    python jpg.py --jpg cat.jpg --secret secret.txt --output hidden.jpg --method insert
```
Ejecting secret file:
```
    python jpg.py --jpg hidden.jpg --output extracted.txt --method eject
```
