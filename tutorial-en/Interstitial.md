## Integration Guide

> Note: Be sure that SDK is **initialzed** correctly, see [[Initialize SDK]].

Interstitial ad is displayed in the form of an inserted UI (half screen dialog box or full-screen UI).

Example codes are listed below, for a complete example please refer to **[int-demo][int-demo]**

```cpp
class InterstitialAdListener : public AdListener
{public:
    InterstitialAdListener(Interstitial& interstitial) : mInterstitial(interstitial){}
    virtual ~InterstitialAdListener(){}
    virtual void onLoaded() override{
        mInterstitial.show();
    }
    virtual void onClosed()  override{}
    virtual void onOpened() override{}
    virtual void onClicked() override{}
   virtual void onError(const AdError& error)  override{}
private:
    Interstitial& mInterstitial;
};
AdRequest& request =  AdRequest::newBuilder().pub("ssr@debuginterstitial").build();
//Interstitial mInterstitial;
//InterstitialAdListener  mInterstitialAdListener;
mInterstitial.setListener(mInterstitialAdListener);
mInterstitial.load(request);
```

> NOTE:

> 1. You should invoke `show()` in **Interstitial** when `onLoaded` is called back, or Interstitial will not show correctly.

> 2. **ssr@debuginterstitial** is a test id, **be sure that use the one which developer applied for in product code**.

## DEMO

Once you run the [demo project][demo-project-link] and show the interstitial ad, you should see something like this:

![interstitial-example](https://github.com/uc-union/union-ads-sdk-cocos-demo/wiki/res/ci.png)

[int-demo]: https://github.com/uc-union/union-ads-sdk-cocos-demo/blob/master/demo/jni/src/DemoScene.cpp#L192
[demo-project-link]: https://github.com/uc-union/union-ads-sdk-cocos-demo
