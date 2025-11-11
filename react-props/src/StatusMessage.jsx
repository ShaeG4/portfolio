export default function StatusMessage({isLoggedIn}) {
    if (isLoggedIn) { 
        return <p classname="status logged in"> </p>
    }
    else {
        return <p classname="status logged out"> </p>
    }
}