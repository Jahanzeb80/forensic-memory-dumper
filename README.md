Forensic Memory Dumper (AVML + GUI)

A simple linux based **Digital Forensics tool** that captures live system memory (RAM) using AVML and provides a **GUI interface** for easy use.  
This is intended for **students, researchers, and forensic analysts**.


Features
 
 Capture a **full memory dump** with a single click
 GUI interface (`Tkinter`) – beginner-friendly
 Automatically computes **SHA256 hash** of the dump
 Works with popular forensic tools to analyse the genetrated dump:
     [Volatility3](https://github.com/volatilityfoundation/volatility3)
     [Bulk Extractor](https://github.com/simsong/bulk_extractor)
     [Autopsy](https://www.sleuthkit.org/autopsy/)
     


step-by-step procesure to use this app from installation to memory dump generation 

1    git clone https://github.com/Jahanzeb80/forensic-memory-dumper.git
     cd forensic-memory-dumper
    
2   chmod +x setup.sh
    ./setup.sh                  (if get trouble here use the command **chmod +x avml-linux-amd64** instead of **./setup.sh**)

3   sudo python3 main.py

4   A small window opens. Click “Start Memory Dump”.

    Wait for the dump to complete. When finished, you’ll see:
    Dump file path (usually ./memdump.raw)
    File size (about the same as your RAM)
    SHA256 hash also generated (for integrity/chain-of-custody)
    
    The memory image will be saved where the app is running         

**Analyzing the dump memory**
using **Bulk Extractor** which finds url,emails,keywords,credit card numbers etc (depends upon what used on the computer )

**command**
bulk_extractor -o (for output) define output and in last gave name of dump file /image you created using AVML
bulk_extractor -o ~downloads memdump.raw


using **foremost** which help us to find images, docs etc

**command**
foremost -i (give input file that you make using avml) -o (formost output where you want to save)
foremost -i memdump.raw -o foremost_output




