import re

def remove_prices():
    with open('c:/Users/LENOVO/OneDrive/Desktop/Golde4/coins-bars.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern to match the specific <div> containing the rupees symbol and the numbers/commas
    #  <div class="text-2xl font-headline font-extrabold text-primary mb-4">₹76,400</div>
    pattern = r'<div class="text-2xl font-headline font-extrabold text-primary mb-4">₹[0-9,]+</div>'
    
    # Replace that pattern with an empty string, or we can replace it with a spacer if we want to retain height,
    # but removing it is fine as it's just meant to eliminate the price display.
    new_content = re.sub(pattern, '', content)

    with open('c:/Users/LENOVO/OneDrive/Desktop/Golde4/coins-bars.html', 'w', encoding='utf-8') as f:
        f.write(new_content)

    print("Prices removed from coins-bars.html successfully!")

if __name__ == '__main__':
    remove_prices()
