package SystemDesign.DesignPatterns.Creational.singleton;

public class PaymentGateway {
    
    private static volatile PaymentGateway paymentGatewayInstance;

    public PaymentGateway(){
        System.out.println("Initializing one instanceID");
    }

    public synchronized static PaymentGateway getPaymentGatewayInstance(){
        if (paymentGatewayInstance == null){
            synchronized (PaymentGateway.class){
                
            }
        }
    }
}
