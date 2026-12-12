#!/usr/bin/env python3
import os

def main():
    review = "One star. As your doctor: third packet this week, same 2:04am, and my diagnosis is the only thing getting seasoned is your GPA. The mug stays unwashed; so does the assignment due at nine."
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(review)

if __name__ == '__main__':
    main()