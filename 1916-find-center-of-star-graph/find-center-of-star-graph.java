class Solution {
    public int findCenter(int[][] edges) {
     int n=edges.length;
     int m=edges[0].length;
     int a[]=new int[n+2];
     for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            a[edges[i][j]]+=1;
        }
     } 
     int b=0;
     int ma=0;
     for (int i=0;i<a.length;i++){
        if(a[i]>ma){
            ma=a[i];
            b=i;
        }
     }
     return b;
    }
}