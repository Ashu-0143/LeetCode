int maxDistinct(char* s) {
  int a[26]={0};
  int c=0;
  for(int i =0;s[i]!=NULL;i++)
  {
    if (a[s[i]%26]==0)
    {
      a[s[i]%26]=1;
      c++;
    }
  }
    return c;
}
