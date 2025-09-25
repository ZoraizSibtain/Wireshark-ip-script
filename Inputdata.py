# Reading from a file
with open('input.txt', 'r') as file:
    lines = file.readlines()

def extract_unique_links(lines):
    seen = set()
    unique_links = []
    
    for line in lines:
        link = line.split(" A ")[-1].strip()
        if link not in seen:
            seen.add(link)
            unique_links.append(link)
    
    return unique_links

# Save unique links to output.txt
with open('output.txt', 'w') as file:
    for link in extract_unique_links(lines):
        file.write(link + '\n')