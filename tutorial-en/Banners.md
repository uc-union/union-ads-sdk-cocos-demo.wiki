## Integration Guide

> Note: Be sure that SDK is **initialzed** correctly, see [[Initialize SDK]].

Banner ad is provided to dvelopers in the form of rectangle view. Developers can set its placement and size with great flexibility.

Example codes are listed below, for a complete example please refer to **[Banner Demo][banner-demo]**

```cpp
class BannerAdListener : public AdListener
{public:
    BannerAdListener(Banner& banner) : mBanner(banner){}
    virtual ~BannerAdListener(){}
    virtual void onLoaded() override{mBanner.show();}
    virtual void onClosed() override{}
    virtual void onOpened() override{}
    virtual void onClicked() override{}
   virtual void onError(const AdError& error) override{}
private:
    Banner& mBanner;
};
AdRequest& request =  AdRequest::newBuilder().pub("ssr@debugbanner").build();
//Banner mBanner;
mBanner.setShowPosition(0,0);
mBanner.setListener(mBannerAdListener);// BannerAdListener mBannerAdListener;
mBanner.load(request);
```

> NOTE:        

> 1. Remember to call Banner::show when ad is loaded, or it'll not display to the screen.         
> 2. **ssr@debugbanner** is a test id, **be sure that use the one which developer applied for in product code**.         
> 3. The demo code above only shows how to display a banner at the top of an UI page, if you want to display a banner 
at the bottom of an UI page, see [Display a bottom banner](https://github.com/uc-union/union-ads-sdk-cocos-demo/blob/master/demo/jni/src/DemoScene.cpp#L223).

## DEMO

Once you run the [demo project][demo-project-link] and show the banner ad, you should see something like this:

![banner-example](https://github.com/uc-union/union-ads-sdk-cocos-demo/wiki/res/cb.png)

[banner-demo]: https://github.com/uc-union/union-ads-sdk-cocos-demo/blob/master/demo/jni/src/DemoScene.cpp#L217
[demo-project-link]: https://github.com/uc-union/union-ads-sdk-cocos-demo
