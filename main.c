#include <stdio.h>
#include <stdlib.h>

#define WORD_COUNT = 370200
#define WORD_LENGTH = 5

typedef struct {
    char word[5+1];
    long hash;
} one;
typedef struct {
    char w1[5+1];
    char w2[5+1];
    long hash;
} two;
typedef struct {
    char w1[5+1];
    char w2[5+1];
    char w3[5+1];
    char w4[5+1];
    long hash;
} four;
typedef struct {
    char w1[5+1];
    char w2[5+1];
    char w3[5+1];
    char w4[5+1];
    char w5[5+1];
    long hash;
} five;

char is_heterogram(const char *word) {
    unsigned long check = -1;
    for ( ; *word; word++) {
        check &= 1<<(*word - 'a');
    }
    return check == 0;
}

void get_hash(one *x) {
    char *p = x->word;
    for ( ; *p; p++) {
        x->hash += 1<<(*p - 'a');
    }
}

two combine(one *x, one *y, two *z) {
    if (!(x->hash & y->hash)) return 0;

}

char are_strangers(two *x) {
    return x->hash & y->hash == 0;
}

int main() {
    FILE *words_file = fopen("words_alpha.txt", "r");
    char line[50];
    unsigned word_count = 0;
    char *(words[50]);

    while (fgets(line, 50, words_file)) {
        word_count++;
    }

    words = 
    fseek(words_file, 1, SEEK_SET);

    fclose(words_file);
}