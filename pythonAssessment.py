import re

def count_specific_word(text, search_word):
    count = 0
    start_index = 0
    text_lower = text.lower()
    word_lower = search_word.lower()

    while True:
        found_index = text_lower.find(word_lower, start_index)

        if found_index == -1:
            break
        else:
            count += 1
            start_index = found_index + 1

    return count


def identify_most_common_word(text):
    words = re.findall(r"[A-Za-z]+", text.lower())

    word_counts = {}

    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    if len(word_counts) == 0:
        return ""

    return max(word_counts, key=word_counts.get)


def calculate_average_word_length(text):
    words = re.findall(r"[A-Za-z]+", text)

    total_letters = 0

    for word in words:
        total_letters += len(word)

    if len(words) == 0:
        return 0.0
    else:
        return total_letters / len(words)


def count_paragraphs(text):
    paragraphs = text.split("\n\n")
    paragraph_count = 0

    for paragraph in paragraphs:
        if paragraph.strip() != "":
            paragraph_count += 1

    return paragraph_count


def count_sentences(text):
    sentences = re.split(r"[.!?]+", text)
    sentence_count = 0

    for sentence in sentences:
        if sentence.strip() != "":
            sentence_count += 1

    return sentence_count


article = """
Local officials announced today that the city will begin a major renovation
of the downtown park system starting next month. The project, which has been
years in the planning, aims to improve walking trails, add new playground
equipment, and plant hundreds of new trees throughout the area.

City planners say the renovation will take approximately eight months to
complete. Residents are encouraged to attend a community meeting next week
to share their feedback and learn more about the project timeline. Officials
hope the improvements will encourage more families to spend time outdoors.

The renovation budget was approved by the city council after months of
debate. Some council members raised concerns about the cost, but supporters
argued that the long-term benefits to the community far outweigh the initial
expense. Construction crews are expected to begin work as soon as permits
are finalized.
"""

word_to_search = "the"

specific_word_count = count_specific_word(article, word_to_search)
most_common_word = identify_most_common_word(article)
average_word_length = calculate_average_word_length(article)
paragraph_count = count_paragraphs(article)
sentence_count = count_sentences(article)

print("News Article Analysis")
print("Word count:", specific_word_count)
print("Most common word:", most_common_word)
print("Average word length:", round(average_word_length, 2))
print("Paragraphs:", paragraph_count)
print("Sentences:", sentence_count)

if specific_word_count > 0:
    print("The word was found in the article.")
else:
    print("The word was not found in the article.")