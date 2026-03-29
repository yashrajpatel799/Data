//package com.company;

class mythread1 extends Thread {
    public mythread1(String name) {
        super(name);
    }

    public void run() {
        for(int i = 0; i < 1000; i++) {
            System.out.println("I am thread 1");
        }
    }
}

class mythread5 extends Thread {
    public mythread5(String name) {
        super(name);
    }

    public void run() {
        for(int i = 0; i < 1000; i++) {
            System.out.println("I am thread 5");
        }
    }
}

public class threadconstructor {   // ✅ class defined properly

    public static void main(String[] args) {   // ✅ inside class

        mythread1 t1 = new mythread1("ash");
        mythread5 t5 = new mythread5("Patel");

        t1.start();   // ✅ correct
        t5.start();   // ✅ correct

        System.out.println("Thread id is " + t1.getId());
        System.out.println("Thread name is " + t1.getName());

        System.out.println("Thread id is " + t5.getId());
        System.out.println("Thread name is " + t5.getName());
    }
}