#include <stdio.h>

int find_substring(const char *str, const char *sub) {
    int i, j;

    if (sub[0] == '\0') return 0;

    for (i = 0; str[i] != '\0'; i++) {
        for (j = 0; sub[j] != '\0'; j++) {
            if (str[i + j] != sub[j])
                break;
        }
        if (sub[j] == '\0')
            return i;
    }

    return -1;
}

int main() {
    printf("%d\n", find_substring("hello world", "world"));  // 6
    printf("%d\n", find_substring("hello world", "hello"));  // 0
    printf("%d\n", find_substring("hello world", "llo"));    // 2
    printf("%d\n", find_substring("hello world", "xyz"));    // -1
    printf("%d\n", find_substring("abcabc", "abc"));         // 0
    printf("%d\n", find_substring("abcabc", "cab"));         // 2
    printf("%d\n", find_substring("", "abc"));               // -1
    printf("%d\n", find_substring("abc", ""));               // 0

    return 0;
}
