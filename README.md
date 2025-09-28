# BrainFuckUpdate

### Syntax
- `>` : Increment the pointer (move to the next byte in the array).

- `+` : Increment the value at the pointer.

- `-` : Decrement the value at the pointer.

- `.` : Output the value at the pointer as a character.

### Notes
- Each program has an array of 256 bytes, indexed starting from 0.

- When the pointer is at position 255 and is incremented (>), it wraps around to 0.

- When the value at the pointer reaches 255 and is incremented (+), it wraps around to 0.

- When the value at the pointer reaches 0 and is decremented (-), it wraps around to 255.