# StrongestWork
Abitious completed projects after learning different areas of Python.
I attemping to work with more advanced areas of Threading as well as introduce myself to JSON (Python)

1. # Timer Threading – Concurrent Execution in Python (2 timer threading project 4 complete.py)

## Overview
A Python project demonstrating multithreading by running two independent timer functions concurrently. The program uses Python's `threading` module to execute both timers simultaneously rather than sequentially.

## Key Features
- **Concurrent Timers:** Runs two independent timer functions at the same time.
- **Independent Counting:** Timer 1 counts from 1 to 4, while Timer 2 counts from 10 to 14.
- **Timed Execution:** Uses `time.sleep(1)` to introduce a one-second delay between each count.
- **Thread Synchronisation:** Uses `join()` to ensure the main program waits for both threads to finish before terminating.

## Technical Implementation
The project creates two separate threads using `threading.Thread()`, assigning each timer function as its target. Both threads are started using `start()`, allowing their execution to overlap. The `join()` method synchronises the main program with the completion of both threads.

## Technologies Used
- Python 3
- `threading` module
- `time` module

## Learning Outcomes
Developed an understanding of concurrent execution, thread creation, execution control and basic thread synchronisation in Python.

2. # Threading Race – Sequential Thread Execution in Python (Learning threading 5, race, complete.py)

## Overview
A Python project exploring multithreading through a simulated race between three runners. Each runner is represented by an independent thread that counts from 1 to 3, with a one-second delay between each count.

## Key Features
- **Multiple Threads:** Creates three independent threads representing individual runners.
- **Reusable Function:** Uses a single timer function for all three runners.
- **Execution Delays:** Implements `time.sleep(1)` to simulate progression over time.
- **Thread Synchronisation:** Uses `join()` to ensure each runner completes before the next begins.

## Technical Implementation
The program creates three threads using `threading.Thread()`, passing each runner's name through the `args` parameter. Each thread executes the same timer function but maintains its own input parameters.

Unlike simultaneous multithreading, this implementation starts and joins each thread individually. Consequently, the runners execute sequentially rather than racing concurrently.

## Technologies Used
- Python 3
- `threading` module
- `time` module

## Learning Outcomes
Explored thread creation, function arguments, execution control and thread synchronisation. Developed an understanding of the difference between sequential and concurrent thread execution.

3. # Rock Paper Scissors – Python Game (Rock Paper sissors complete.py)

## Overview
A command-line Rock Paper Scissors game developed in Python. The player competes against a computer opponent that randomly selects one of three possible choices: rock, paper or scissors.

## Key Features
- **Randomised Opponent:** Uses Python's `random` module to generate the computer's choice.
- **User Input:** Accepts player selections through the command line.
- **Input Validation:** Checks that the player's entry is valid before proceeding.
- **Game Logic:** Implements conditional statements to determine wins, losses and draws.
- **User Feedback:** Displays both selections and provides an outcome with corresponding messages and symbols.

## Technical Implementation
The program stores the three possible choices in a list and uses `random.choice()` to select the computer's move. A reusable function generates the computer selection, while a `while` loop validates user input.

Conditional `if`, `elif` and `else` statements implement the game's rules, comparing both selections to determine the outcome.

## Technologies Used
- Python 3
- `random` module
- Conditional statements
- Loops and functions

## Learning Outcomes
Developed practical experience with random number generation, user input validation, conditional logic, functions and implementing rule-based decision systems.

4. # Sports Scoreboard – Real-Time Match Tracking in Python (Scoreboard complete.py)

## Overview
A command-line sports scoreboard developed in Python to track goals and saves during a timed match. The program allows users to configure match duration, enter an opponent's name and record match events while an independent timer runs in the background.

## Key Features
- **Match Configuration:** Accepts an opponent's name and a user-defined match duration.
- **Concurrent Timer:** Uses multithreading to run the match countdown independently of the main program.
- **Live Score Tracking:** Records goals for both teams throughout the match.
- **Save Tracking:** Maintains separate save statistics for each team.
- **Event-Based Control:** Uses `threading.Event()` to signal when the match timer expires.
- **Match Termination:** Stops accepting further match events when the timer finishes.

## Technical Implementation
The project uses Python dictionaries to store team names, goals and saves. Reusable functions increment statistical counters, while a separate timer thread uses `time.sleep()` to track match duration. A threading event communicates match completion to the main loop through `is_set()`.

## Technologies Used
- Python 3
- `threading` and `time` modules
- Dictionaries, functions and conditional logic

## Learning Outcomes
Explored concurrent programming, event signalling, data management and real-time user interaction.

5. # Python Multithreading – Main Thread and Background Thread (small threading project complete.py)

## Overview
A small Python project demonstrating concurrent execution between the main program and a separately created thread. Both processes run independent counting loops, displaying their progress while operating simultaneously.

## Key Features
- **Background Thread:** Creates a separate thread to execute a counting function.
- **Concurrent Execution:** Runs the background thread alongside the main program.
- **Independent Counters:** Both execution paths count from 1 to 5.
- **Timed Intervals:** Uses `time.sleep(1)` to introduce one-second delays between iterations.

## Technical Implementation
The project uses Python's `threading` module to create a new thread, assigning the `counter()` function as its target. Calling `thread.start()` begins its execution independently of the main thread.

Meanwhile, the main program runs its own counting loop. Both execution paths use `time.sleep()` to create timed intervals, allowing their outputs to interleave rather than requiring one process to finish before the other begins.

## Technologies Used
- Python 3
- `threading` module
- `time` module

## Learning Outcomes
Developed an understanding of main-thread execution, background threads, concurrent processing and how independent tasks can operate simultaneously.

6. # Image Steganography – Binary Message Encoding in Python (Steganography_Encoder_incomplete.py)

## Overview
A Python project exploring image steganography by embedding hidden text messages directly into digital images. The program uses Least Significant Bit (LSB) encoding to store information within image pixel data while minimising visible changes to the original image.

## Key Features
- **Message Encoding:** Converts text into UTF-8 bytes and then binary data.
- **LSB Embedding:** Stores individual bits within the least significant bit of each pixel's red colour channel.
- **Data Integrity:** Generates a CRC32 checksum to support message verification.
- **Packet Structure:** Uses a custom header containing a magic identifier, message length and checksum.
- **Repeated Encoding:** Embeds multiple copies of the message packet across the available image pixels.
- **PNG Output:** Saves the encoded image in lossless PNG format.

## Technical Implementation
The project uses Pillow to manipulate RGB pixel data, `struct` to construct a binary packet and `zlib` to calculate checksums. A custom function converts bytes into individual bits before embedding them into pixel values.

## Technologies Used
- Python 3
- Pillow (PIL)
- `struct` and `zlib`

## Learning Outcomes
Explored binary data representation, pixel manipulation, data integrity, packet structures and information hiding through digital image processing.

7. # Image Steganography – LSB Message Decoding in Python (Stegaonography decoder complete.py)

## Overview
A Python project investigating image steganography and the recovery of hidden messages from digital images. This was an early experimental attempt to understand how Least Significant Bit (LSB) encoding works and how image manipulation can affect embedded information.

## Key Features
- **Pixel Extraction:** Reads RGB pixel data across the entire image.
- **LSB Decoding:** Extracts the least significant bit of each pixel's red colour channel.
- **Binary Conversion:** Reconstructs extracted bits into bytes.
- **Text Reconstruction:** Converts binary data into readable UTF-8 text.
- **Message Detection:** Searches for an ending marker (`###END###`) to identify the end of an embedded message.

## Technical Implementation
The project uses Pillow to access image pixels and extract their binary information. Nested loops process every pixel, collecting individual bits before grouping them into eight-bit bytes. These bytes are subsequently decoded into text.

## Technologies Used
- Python 3
- Pillow (PIL)
- Binary data processing
- RGB pixel manipulation

## Learning Outcomes
Explored digital steganography, binary encoding, image processing and the relationship between pixel manipulation and data integrity. Investigated how localised image modifications can affect hidden information and motivated the development of more resilient message-encoding techniques.