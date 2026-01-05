#!/usr/bin/env python3

import argparse
import os
import sys

SOI_MARKER = b'\xFF\xD8'
EOI_MARKER = b'\xFF\xD9'


def insert_secret(jpg_file, secret_file, output_file):
    try:
        with open(jpg_file, 'rb') as f:
            jpg_data = f.read()
        
        if not jpg_data.startswith(SOI_MARKER):
            print(f"Error: {jpg_file} is not a valid JPEG file")
            return False
        
        eoi_positions = []
        pos = 0
        while True:
            pos = jpg_data.find(EOI_MARKER, pos)
            if pos == -1:
                break
            eoi_positions.append(pos)
            pos += 2
        
        if not eoi_positions:
            print("Error: No EOI marker found in JPEG file")
            return False
        
        last_eoi = eoi_positions[-1]
        
        with open(secret_file, 'rb') as f:
            secret_data = f.read()
        
        output_data = jpg_data[:last_eoi + 2] + secret_data
        
        with open(output_file, 'wb') as f:
            f.write(output_data)
        
        print(f"Success! Secret inserted into {output_file}")
        print(f"Original JPEG size: {len(jpg_data)} bytes")
        print(f"Secret data size: {len(secret_data)} bytes")
        print(f"Output file size: {len(output_data)} bytes")
        
        return True
        
    except Exception as e:
        print(f"Error during insertion: {e}")
        return False


def extract_secret(jpg_file, output_file):
    try:
        with open(jpg_file, 'rb') as f:
            data = f.read()
        
        if not data.startswith(SOI_MARKER):
            print(f"Error: {jpg_file} is not a valid JPEG file")
            return False
        
        eoi_pos = data.rfind(EOI_MARKER)
        if eoi_pos == -1:
            print("Error: No EOI marker found")
            return False
        
        secret_start = eoi_pos + 2
        secret_data = data[secret_start:]
        
        if not secret_data:
            print("No hidden data found after EOI marker")
            return False
        
        with open(output_file, 'wb') as f:
            f.write(secret_data)
        
        print(f"Success! Secret extracted to {output_file}")
        print(f"Extracted data size: {len(secret_data)} bytes")
        
        return True
        
    except Exception as e:
        print(f"Error during extraction: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description='Hide/extract data after JPEG EOI marker (0xFFD9)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --jpg original.jpg --secret document.txt --output hidden.jpg --method insert
  %(prog)s --jpg hidden.jpg --output extracted.txt --method eject
        """
    )
    
    parser.add_argument('--jpg', required=True, help='Input JPEG file')
    parser.add_argument('--secret', help='Secret file to hide (for insert method)')
    parser.add_argument('--output', required=True, help='Output file')
    parser.add_argument('--method', required=True, choices=['insert', 'eject'], 
                       help='Method: insert or eject')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.jpg):
        print(f"Error: JPEG file '{args.jpg}' not found")
        sys.exit(1)
    
    if args.method == 'insert':
        if not args.secret:
            print("Error: --secret argument required for insert method")
            sys.exit(1)
        if not os.path.exists(args.secret):
            print(f"Error: Secret file '{args.secret}' not found")
            sys.exit(1)
        
        if insert_secret(args.jpg, args.secret, args.output):
            print("\nNote: The output file is still a valid JPEG image.")
            print("Most image viewers will show it normally.")
        else:
            sys.exit(1)
    
    elif args.method == 'eject':
        if extract_secret(args.jpg, args.output):
            print("\nNote: Extracted data is saved as a binary file.")
            print("You may need to rename it with the correct extension.")
        else:
            sys.exit(1)


if __name__ == '__main__':
    main()
