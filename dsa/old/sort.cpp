// // #include"iostream"
// // #include"algorithm"
// // using namespace std;
// // int partion( int a[], int low ,int high){
// //     int  pivot=a[high];
// //     int  i =low-1;
// //     for(int j =low; j<high; j++ ){
// //         if(a[j] <pivot){
// //             i++;
// //             swap(a[i],a[j]);
// //         }
// //     }
// //     swap(a[i+1],a[high]);
// //     return i+1 ;
// // }
// // void quicksort(int a[],int low,int high){
// //   if(low<high){
// //     int pi =partion(a ,low,high);
// //     quicksort(a, low, pi -1);
// //     quicksort(a , pi +1, high);
// //   }
// // }
// // int main(){
// //     int n =5;
// //     int a[5] ={ 50,3,1,60,45};
// //     // cout<<"enter the size of array"<<endl;
// //     // cin>> n;
// //     // int a[n];
// //     // for(int i=0;i<n;i++){
// //     //     cout<<"enter";
// //     //     cin>>a[i];
// //     // }
// //     //logic of insersion
    
// //     //logic of quick sort
// //     quicksort(a,0,n-1);                                                                                                                                       

// //     for(int k=0; k<n; k++){
// //         cout<<a[k]<<endl;
// //     }
// //     return 0;
// // }
// #include <iostream>
// using namespace std;

// #define SIZE 100

// class ArrayLinkedList {
// private:
//     int data[SIZE];
//     int next[SIZE];
//     int head;
//     int freeIndex;

// public:
//     ArrayLinkedList() {
//         head = -1;
//         freeIndex = 0;
//         for (int i = 0; i < SIZE; i++) {
//             next[i] = -1;
//         }
//     }

//     // Insert at end
//     void insert(int value) {
//         if (freeIndex >= SIZE) {
//             cout << "List Overflow\n";
//             return;
//         }

//         data[freeIndex] = value;
//         next[freeIndex] = -1;

//         if (head == -1) {
//             head = freeIndex;
//         } else {
//             int temp = head;
//             while (next[temp] != -1) {
//                 temp = next[temp];
//             }
//             next[temp] = freeIndex;
//         }

//         cout << value << " inserted at index " << freeIndex << endl;
//         freeIndex++;
//     }

//     // Search for a value
//     void search(int value) {
//         int temp = head;
//         while (temp != -1) {
//             if (data[temp] == value) {
//                 cout << value << " found at index " << temp << endl;
//                 return;
//             }
//             temp = next[temp];
//         }
//         cout << value << " not found in the list\n";
//     }

//     // Display the list
//     void display() {
//         int temp = head;
//         cout << "Linked List: ";
//         while (temp != -1) {
//             cout << data[temp] << " -> ";
//             temp = next[temp];
//         }
//         cout << "NULL\n";
//     }
// };

// int main() {
//     ArrayLinkedList list;

//     list.insert(10);
//     list.insert(20);
//     list.insert(30);
//     list.display();

//     list.search(20);
//     list.search(40);

//     return 0;
// // }
// #include"iostream"
// using namespace std;
// #define size 100
// class list{
// private:
//     int data[SIZE];
//     int next[SIZE];
//     int head;
//     int i;
// public:
//   list(){
//     head =0;
//     i=0;
//     for(int j=0;j<=SIZE;j++){
//         next[j]=-1;

//     } 
// }    
// void insert(int val){
//     if(i>= SIZE){
//         cout<< "overflow"<<endl;
//     }
//     data[i] =val;
//     if(head == -1){
//         head =i;
//         next[i]=head
//     } else{
//         int temp = head;
//         while(next[i] != head){
//             temp=next[temp];
//         }
//     }
//     cout<< val<<"insarted at"<<i<< endl;
//     i++;
// }
 
// void search( int val){
//     if(head ==-1){
//         cout<<"list is empty"<<endl;
//     }
//     int temp =head;
//     do{
//         if(data[temp] == head){
//             cout<< "found";
//             return ;
//         } 
//     }while(temp !=head);
//     Cout<<"not found";

// }
// void display(){
//     int temp = head;
//     do{
//         cout<< data[temp] << "-->";
//         temp =next[temp];
//     }while( data[temp] != head);
// }

// };
// int main(){
//     list l;
//     l.insert(10);
        
//     l.insert(20);
//     l.insert(10);
//     l.display();
//     l.search(20);
//     return 0;
// }/
