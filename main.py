#!/usr/bin/env python3
import os

def main():
    review = "One star. Fourth boil tonight, 2:04am, because you lost the pot again. I signed up to be dinner, not a witness to your life choices - the seasoning deserved better than tears."
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(review)

if __name__ == '__main__':
    main()