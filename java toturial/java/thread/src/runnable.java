package com.company;

class myrunnable1 implements Runnable {
    public void run() {
        System.out.println("I am a thread 1");
    }
}

class myrunnable2 implements Runnable {
    public void run() {
        System.out.println("I am a thread 2");
    }
}

public class runnable {
    public static void main(String[] args) {   // ✅ FIXED
        myrunnable1 r1 = new myrunnable1();
        Thread t1 = new Thread(r1);

        myrunnable2 r2 = new myrunnable2();
        Thread t2 = new Thread(r2);

        t1.start();
        t2.start();
    }
}