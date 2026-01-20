#include<stdio.h>
int main(){
          int a;
          printf("enter number");
          scanf("%d",&a);
          int fact=1;
          for(int i=1;i<=a;i++){
                    fact=fact*i;
          }
          printf("factorial is ",fact);
          return 0;
}
