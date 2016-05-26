### API说明

*** 

## API相关接口类及参数说明
###.1 AdSDK
AdSDK是广告SDK的初始化控制类，主要用于对SDK的初始化。

主要接口及参数说明：
```cpp
public static void init()
```
**使用**：广告SDK的初始化函数，必须在其他广告API调用之前被调用，推荐在程序初始化的时候被调用。   

###.2 AdRequest
AdRequest标识一个广告请求，可以通过AdRequest::Builder设置广告请求的参数并构建广告请求。
AdRequest.Builder主要接口及参数说明：
```cpp
AdRequest& build()
```
**使用**：构建AdRequest对象。   
**返回值**：返回一个全新构建的AdRequest对象的引用，在使用的时候每个广告请求应当构建一个全新的AdRequest对象。   

```cpp
Builder& pub(const std::string& pub)
```
**使用**：设置广告请求的pub.
**参数**：   
`pub`： 广告请求的pub。   
**返回值**：AdRequest::Builder实例对象的引用。   


```cpp
Builder& testDeviceId(const std::string& testDeviceId)
```
**使用**：设置测试用的deviceId.   
**参数**：   
`testDeviceId`： 通常是第三方广告SDK（facebook等）的测试请求参数，一般SDK会从Logcat输出相关testDeviceId的提示信息,该参数仅用于测试,软件发布之前请删除该参数调用。   
**返回值**：AdRequest::Builder实例对象的引用。   

```cpp
Builder& withParams(const Params& param)
```
**使用**：设置广告请求的附加请求参数。该参数由额外的Param builder构建，比如NativeAdRequestParamBuilder（Native广告有额外的广告请求参数）。   
**参数**：   
`param`： 要请求的广告所需的附加参数。   
**返回值**：`AdRequest::Builder`实例对象的引用。   
###.3 Ad
标识一个广告，可以通过一个AdRequest加载广告内容。虽然在使用中我们会使用它的子类Banner(条幅广告), Interstitial(插屏广告）, NativeAd（原生广告）， 但对外可见的接口只是Ad中的接口，所以这里只介绍Ad中的接口。

主要接口及参数说明：
```cpp
void setListener(AdListener* listener)
```
**使用**：设置广告事件监听器，用来监听广告加载的状态，广告是否被点击或打开等。   
**参数**：   
`adListener`： 广告加载监听器，listener的生命周期由调用者管理。   

```cpp
void load(const AdRequest& request)
```
**使用**：开始加载广告。   
**参数**：   
`adRequest`： 广告请求对象，包含着广告请求的参数，使用AdRequest::Builder构建。   

```cpp
void stopLoading()
```
**使用**：停止广告加载。   

###.4 AdListener
广告事件监听器，监听广告加载的过程和结果，比如广告加载是否成功，广告是否被点击等。

主要接口及参数说明：
```cpp
void onLoaded()
```
**使用**：广告被成功加载。   

```cpp
void onClosed()
```
**使用**：广告被关闭。   

```cpp
void onOpened()
```
**使用**：广告被打开。   

```cpp
void onClicked()
```
**使用**：广告被点击。   

```cpp
void onError(const AdError& error)
```
**使用**：广告加载出错。   
**参数**：   
`error`： 广告出错信息   
###.5 AdError
广告出错的错误信息。包括错误码和详细的错误信息。
主要错误码如下：

|错误码|对应值|含义|
|-----|------|---|
|ERROR_CODE_NETWORK_ERROR|1000|网络错误|
|ERROR_CODE_NO_FILL|1001|没有匹配的广告|
|ERROR_CODE_INTERNAL_ERROR|1002|内部错误|
|ERROR_CODE_SERVER_ERROR|1003|服务器错误|
|ERROR_CODE_REMOTE_CLOSED|1004|远端被关闭|
```cpp
int getErrorCode() const
```
**使用**：获取错误码，错误码如上表所述   
**返回值**：错误码。   

```cpp
const std::string& getErrorMsg() const
```
**使用**：获取错误详细信息。   
**返回值**：详细错误信息。   

###.6 Banner
条幅广告。
主要接口及参数说明（其他接口见.3)：
```cpp
void setShowRect(int x, int y, int w, int h)
```
**使用**：设置banner的显示区域，注意这里需要开发者做坐标转换。   
**参数**：   
`x`： banner的显示区域的左上角x坐标，坐标以像素为单位。   
`y`： banner的显示区域的左上角y坐标，坐标以像素为单位。   
`w`： banner的显示区域的宽度，坐标以像素为单位。   
`h`： banner的显示区域的高度，坐标以像素为单位。   

```cpp
void setShowPosition(int x, int y)
```
**使用**：设置banner显示区域的起点， banner显示区域的长度和宽度为banner自身的长度和宽度。  
**参数**：   
`x`： banner的显示区域的左上角x坐标，坐标以像素为单位。   
`y`： banner的显示区域的左上角y坐标，坐标以像素为单位。   

```cpp
void show()
```
**使用**：显示广告，在广告加载成功之后调用。   

###.7 InterstitialAd
插屏广告。

主要接口及参数说明（其他接口见.3)：
```cpp
void show()
```
**使用**：显示广告，在广告加载成功之后调用。   

###.8 NativeAd
原生广告。原生广告成功获取之后会返回给用户，主要包括四个部分：标题，广告详细描述，图标地址和封面大图地址。用户在广告成功加载之后可以通过以下接口获取相关信息。

主要接口及参数说明：（其他接口见.3)：
```cpp
const std::string& getTitle() const
```
**使用**：获取原生广告的标题。   
**返回值**：原生广告的标题。   

```cpp
const std::string& getDescription() const
```
**使用**：获取原生广告的广告详细描述信息。   
**返回值**：原生广告的广告详细描述信息。   

```cpp
const std::string& getIconUrl() const
```
**使用**：获取原生广告图标地址。   
**返回值**：原生广告图标地址。   

```cpp
const std::vector<Image>& getCovers() const
```
**使用**：获取原生广告的封面大图,一般为不同尺寸的多个大图,用户可根据需要选择合适的尺寸使用,同时SDK也提供了工具方法用于根据指定尺寸过滤,见`filterImageBySize`。   
**返回值**：原生广告的封面大图。   

```cpp
Image filterImageBySize(int width, int height) const
```
**使用**： 指定尺寸过滤封面大图,如果有匹配的上的,则返回该大图,否则返回一个无效的`Image` 对象,用户可以通过`isValid`函数判断位图是否有效.
**参数**：   
`width`： 期望的图片宽度，以dip为单位。   
`height`： 期望的图片高度，以dip为单位。    
**返回值**：过滤的结果图,使用isValid判断这个图片是否有效。   

###.9 Util
工具类，用于将dip转换为相应的pixel值。

主要接口及参数说明：
```cpp
int dp2Pixel(int dp)
```
**使用**：获取指定dip值在当前设备上的pixel值。   
**返回值**：pixel值。 