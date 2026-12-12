#!/usr/bin/env python3
import os

def main():
    review = "One star. Three sessions this week, same 2am slot, and you arrive crying with an unwashed mug. I am forty cents of therapy, not a miracle. Bring the assignment at nine."
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(review)

if __name__ == '__main__':
    main()