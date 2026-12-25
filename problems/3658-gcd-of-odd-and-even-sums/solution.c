int max , min;
void maxi(int f,int s)
{
    if (f>s)
    {
    max=f;
    min=s;
    }
    else
    {
        min=f;
        max=s;
    }
}
int gcd(int first,int second)
{
    int remainder = first%second;
    int val;
    if(remainder!=0)
    {
        val=gcd(second,remainder);
    }
    return remainder;
}
int gcdOfOddEvenSums(int n) {
   int odd=-1,sum_odd=0,i=0;
   if (n!=1){
    while(i<n)
  {
    odd+=2;
    sum_odd+=odd;
      i++;
  }
  
    maxi(sum_odd,sum_odd+n);
 return gcd(max,min);
    }else return n;
    }
