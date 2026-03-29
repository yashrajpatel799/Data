package com.company;

class Mythread1 extends Thread{
     @Override
    public void run(){
         while(true){
             System.out.println("My Cooking Thread is Running");
             System.out.println("I am Happy");
         }
     }
}
class Mythread2 extends Thread{
    @Override
    public void run(){
        while(true){
            System.out.println("My Cooking Thread is Running");
            System.out.println("I am Happy");
        }
    }
}
public class mythread{
    public static void  main(String []args){
        Mythread1 t1 =new Mythread1();
        Mythread2 t2 = new Mythread2();
        t1.start();

        t2.start();

    }
}