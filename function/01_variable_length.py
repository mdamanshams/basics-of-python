# *t ka matlab hai "Arbitrary Arguments" (yaani aap is function mein kitne bhi numbers pass kar sakte hain)
# Saare pass kiye gaye numbers ek 'tuple' ban jate hain jiska naam 't' hai.
def fun(*t):  
    x = 0  # Yahan hum sum (total) store karne ke liye ek variable 'x' bana rahe hain aur uski value 0 set kar rahe hain.

    # Yeh loop 't' tuple ke har ek number (i) par chalega.
    for i in t:
        x = x + i  # Har number ko 'x' (total sum) mein add karte ja rahe hain (Accumulator logic).

    # len(t) batata hai ki aapne total kitne numbers pass kiye hain.
    # Average nikalne ke liye Total Sum (x) ko total numbers (len(t)) se divide kar rahe hain.
    print("average of numbers is ", x / len(t))


# --- Function Calls (Yahan hum function ko test kar rahe hain) ---

# 1. 8 numbers pass kiye. x = inka sum, len(t) = 8. (Output: sum/8)
fun(321, 2343, 356, 5, 6, 7, 8, 9)

# 2. 5 numbers pass kiye. x = inka sum, len(t) = 5. (Output: sum/5)
fun(23, 23, 45, 54, 1)

# 3. 3 numbers pass kiye. x = inka sum, len(t) = 3. (Output: sum/3)
fun(12, 13, 1213)