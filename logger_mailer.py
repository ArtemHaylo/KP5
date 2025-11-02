import datetime 
logLvl = "debug" 
LOGS_ = [] 
 
def LOG(levelName, msgText): 
    stamp = datetime.datetime.now().isoformat() 
    rec = stamp + " [" + levelName + "] " + msgText 
    LOGS_.append(rec) 
    if logLvl == "debug": 
        print(rec) 
 
def SendMsg(userName, textBody, RETRIES="3"): 
    nTry = 0 
    while nTry < int(RETRIES): 
        try: 
            if len(userName)==0: 
                raise Exception("no user") 
            if nTry < 1: 
                raise Exception("transient") 
            LOG("info","sent to "+userName+": "+textBody) 
            return True 
        except Exception as e: 
            LOG("warn","retry "+str(nTry)+" error:"+str(e)) 
            nTry += 1 
    return False 
 
def snap(): 
    print("\n".join(LOGS_)) 
    return len(LOGS_) 
 
if __name__ == "__main__": 
    SendMsg("alice","hello") 
    SendMsg("","fail") 
    snap()