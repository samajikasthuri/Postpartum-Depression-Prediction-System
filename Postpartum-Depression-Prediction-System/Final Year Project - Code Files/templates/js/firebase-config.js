// Import necessary Firebase functions
import { initializeApp } from "https://www.gstatic.com/firebasejs/11.5.0/firebase-app.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/11.5.0/firebase-auth.js";
import { getFirestore } from "https://www.gstatic.com/firebasejs/11.5.0/firebase-firestore.js";

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyAc7WWwnJPMuagn_pZ24WdrSZJa2t_nTfw",
  authDomain: "ppd-predictor.firebaseapp.com",
  projectId: "ppd-predictor",
  storageBucket: "ppd-predictor.firebasestorage.app",
  messagingSenderId: "580093813362",
  appId: "1:580093813362:web:d01f477bdedffcb3ca58eb"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Export Auth and Firestore instances
export const auth = getAuth(app);
export const db = getFirestore(app);