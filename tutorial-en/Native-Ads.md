## Integration Guide
【Experimental functions are being developed, coming soon】

> Note: Be sure that SDK is **initialzed** correctly, see [[Initialize SDK]].

Native ads are the type of ads Ad SDK can offer, where developers enjoy the greatest flexibility. Ad SDK only returns the relevant sources of the ads to the developer, and developer himself would decide the placement, size and layout of the ads.

Example codes are listed below, for a complete example please refer to **[Native Demo][native-demo]**

```cpp
class NativeAdListener : public AdListener
{public:
    NativeAdListener(NativeAd& nativeAd) : mNativeAd(nativeAd){}
    virtual ~NativeAdListener(){}
    virtual void onLoaded() override{
        LOGD("NativeAdListener:%s", mNativeAd.getTitle().c_str());
        LOGD("NativeAdListener:%s", mNativeAd.getDescription().c_str());
        LOGD("NativeAdListener:%s", mNativeAd.getIconUrl().c_str());
        const std::vector<Image>& imgs = mNativeAd.getCovers(); 
        // ... do something with imgs
    }
    virtual void onClosed()  override{}
    virtual void onOpened() override{}
    virtual void onClicked() override{}
   virtual void onError(const AdError& error)  override{}
private:
   NativeAd& mNativeAd;
};
AdRequest& request =  AdRequest::newBuilder().pub("ssr@debugnative").build();

//NativeAd mNativeAd;
//NativeAdListener  mNativeAdListener;
mNativeAd.setListener(mNativeAdListener);
mNativeAd.load(request);
```

> NOTE: **ssr@debugnative** is a test id, **be sure that use the one which developer applied for in product code**.

### Image Filter

Developer can get all the cover images  by `NativeAd::getCovers()` method. And developer should pick up a appropriate one according to demands.

The SDK provide a helper method`NativeAd::filterImageBySize` to help developer to simplify filtering images by passing the expected width & height (dp).

> Note:

> `NativeAd::filterImageBySize` may return a invalid `Image` if can not find a matched image approached to expected width & height, developer can use `Image::isValid` to judge if an image is valid or not.

## DEMO

Once you run the [demo project][demo-project-link] and show the native ad, you should see something like this:

![native-ads-example](https://github.com/uc-union/union-ads-sdk-cocos-demo/wiki/res/cn.png)

[native-demo]: ttps://github.com/uc-union/union-ads-sdk-cocos-demo/blob/master/demo/jni/src/DemoScene.cpp#L197
[demo-project-link]: https://github.com/uc-union/union-ads-sdk-cocos-demo
