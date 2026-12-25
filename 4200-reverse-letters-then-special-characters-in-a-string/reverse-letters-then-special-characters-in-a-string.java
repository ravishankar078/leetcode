class Solution {
    public String reverseByType(String s) {
        ArrayList<Character> a = new ArrayList<>();
        ArrayList<Character> b = new ArrayList<>();

        int c = 0, d = 0;

        for (char ch : s.toCharArray()) {
            if (Character.isLetter(ch)) {
                a.add(ch);
                c++;
            } else {
                b.add(ch);
                d++;
            }
        }

        int x = 0, y = 0;
        StringBuilder z = new StringBuilder();

        for (int i = 0; i < s.length(); i++) {
            if (Character.isLetter(s.charAt(i))) {
                z.append(a.get(c - x - 1));
                x++;
            } else {
                z.append(b.get(d - y - 1));
                y++;
            }
        }

        return z.toString();
    }
}