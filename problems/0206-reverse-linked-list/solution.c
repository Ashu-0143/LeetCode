struct ListNode* temp2;
struct ListNode* reverse(struct ListNode* head,struct ListNode* temp) 
{
  if (temp->next!=NULL)
  temp=reverse(temp,temp->next);
  else 
    temp2=temp;   
    temp->next=head;
    temp=temp->next;    
    return temp;
}

struct ListNode* reverseList(struct ListNode* head) {
  struct ListNode* temp3;
  if(!(head&&head->next))
  return head;
  temp3=reverse(head,head->next);
   temp3->next=NULL;
  return temp2;
}
