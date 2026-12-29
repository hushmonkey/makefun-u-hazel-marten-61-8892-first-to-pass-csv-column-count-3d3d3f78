import sys

def count_csv_fields(line):
    # Remove trailing newline
    line = line.rstrip('\n')
    # If line is empty, it still counts as one field
    if line == '':
        return 1
    
    # Initialize field count and quote flag
    field_count = 0
    in_quotes = False
    i = 0
    while i < len(line):
        if line[i] == '"' and (i == 0 or line[i-1] != '"'):
            # Toggle quote flag
            in_quotes = not in_quotes
        elif line[i] == ',' and not in_quotes:
            # End of field
            field_count += 1
        i += 1
    
    # Add the last field
    field_count += 1
    return field_count

def main():
    input_file = '/input/' + sys.argv[1] + '.in'
    output_file = '/output/' + sys.argv[1] + '.out'
    
    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            field_count = count_csv_fields(line)
            outfile.write(f"{field_count}\n")

if __name__ == "__main__":
    main()