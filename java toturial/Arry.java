import java.lang.reflect.Array;
import java.util.Arrays;
public class Arry {
    public static void main(String[] args){
        // int maths=98;
        // int che = 95;
        // int phy = 95;
        int[] marks=new int[3];
        marks[0]=97;
        marks[1]=65;
        marks[2]=98;
        System.out.println(marks[2]);
        System.out.println(marks.length);
        Arrays.sort(marks);
        System.out.println(marks[0]);
    }
}
