import java.util.Scanner;
public class mini {
    public static void main(String[] args){
        int n = (int)(Math.random()*100);
        
        int user ;
        Scanner sc = new Scanner(System.in);
        do{
            System.out.println("Guess the no. : ");
            user = sc.nextInt();
            if(user == n){
                System.out.println("you coorect no.");
            }
            else if(user > n) {
                System.out.println(" too l;arge");
            } else {
                System.out.println(" too small");
            }
        } while(user > 0);
    }
}