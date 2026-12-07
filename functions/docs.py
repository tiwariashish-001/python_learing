# Step 1: Ek function banana aur uski docstring likhna
def area_of_rectangle(length: float, width: float) -> float:
    """
    Yeh function ek rectangle (ayat) ka area calculate karta hai.

    Parameters:
    length (float): Rectangle ki lambai.
    width (float): Rectangle ki chaudai.

    Returns:
    float: Rectangle ka kul kshetrafal (Area).
    """
    return length * width


# Step 2: Pehla tarika ( help() function ka use karke print karna )
print("--- HELP() FUNCTION KA OUTPUT ---")
help(area_of_rectangle)

print("\n" + "="*50 + "\n") # Line break ke liye

# Step 3: Dusra tarika ( __doc__ attribute ka use karke print karna )
print("--- __DOC__ ATTRIBUTE KA OUTPUT ---")
print(area_of_rectangle.__doc__)