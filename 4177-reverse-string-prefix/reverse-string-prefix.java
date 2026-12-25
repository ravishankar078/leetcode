class Solution {
    public String reversePrefix(String s, int k) {
     int n=s.length();
     StringBuilder a=new StringBuilder();
     if(k<2)
     return s;
     for(int i=0;i<n;i++){
        if(i<k)
        a.append(s.charAt(k-1-i));
        else
        a.append(s.charAt(i));
    }
     return a.toString();
    }
}