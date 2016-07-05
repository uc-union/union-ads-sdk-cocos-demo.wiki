### API Introduction

*** 

## Relevant Interfaces and Parameters for API
###.1 AdSDK
AdsSDK is the initialization control class of ad SDK, which is mainly used for the initialization of SDK. 

Main interface and parameter, 
```cpp
public static void init()
```
**Instruction**：Initialization function of SDK.   

###.2 AdRequest::Builder
AdRequest identifies an ad request，which can use AdReques::Builder to set the parameter of the AdRequest and Build the ad request.
Main interface and parameter:
```cpp
AdRequest& build()
```
**Instruction**：Create AdRequest object.   
  
**Returned Value**：Return a newly created AdRequest object. Each ad request should create a new AdRequest object.       

```cpp
Builder& pub(const std::string& pub)
```
**Instruction**：Set pub for request ad.
       
**Parameters**：      

`pub`： Pub for ad request.    

**Returned Value**：AdRequest::Builder object.     


```cpp
Builder& testDeviceId(const std::string& testDeviceId)
```
**Instruction**：Set deviceId for testing.

**Parameters**：      

`testDeviceId`： deviceId for testing.

**Returned Value**：AdRequest::Builder object.

```cpp
Builder& withParams(const Params& param)
```
**Instruction**：Set additional request parameters for the ad request. This parameter is created by additional Param builder, such as NativeAdRequestParamBuilder (Native ads come with additional ad request parameters). 

**Parameters**：   
`param`： Additional parameter.

**Returned Value**：`AdRequest::Builder` object.

###.3 Ad
Identify an ad, you can load ad content via AdRequest. We usually use its sub-class, Banner, InterstitialAd, NativeAd. But only Ad interface is visible. 

Here are the main interface and parameter description for the Ad interface:
```cpp
void setListener(AdListener* listener)
```

**Instruction**：Set ad event listener to listen in to the ad loading status, whether ads are clicked or opened.   

**Parameter**：   

`adListener`： Ad loading listener.

```cpp
void load(const AdRequest& request)
```

**Instruction**：Start to load ad.

**Parameter**：   

`adRequest`： Ad request object, including ad request parameters.

```cpp
void stopLoading()
```
**Instruction**：Stop ad loading.

###.4 AdListener
Ad event listener, is used to watch the loading process and outcome for ads, such as whether ads are successfully loaded or clicked. 

Main interface and parameters:

```cpp
void onLoaded()
```
**Instruction**：Ads are successfully loaded.

```cpp
void onClosed()
```
**Instruction**：Ads are closed.

```cpp
void onOpened()
```
**Instruction**：Ads are opened.  

```cpp
void onClicked()
```
**Instruction**：Ads are clicked. 

```cpp
void onError(const AdError& error)
```
**Instruction**：Error occurs during ad loading.
   
**Parameter**：  
 
`error`： Ad error details.

###.5 AdError
Ad error message, including error code and detailed error message. 

Main error codes, 

|Error code|Corresponding Value|Meaning|
|-----|------|---|
|ERROR_CODE_NETWORK_ERROR|1000|Network error|
|ERROR_CODE_NO_FILL|1001|No match ads|
|ERROR_CODE_INTERNAL_ERROR|1002|Internal error|
|ERROR_CODE_SERVER_ERROR|1003|Server error|
|ERROR_CODE_REMOTE_CLOSED|1004|Remote server is shut down. |
```cpp
int getErrorCode() const
```
**Instruction**：Get error code, as described above
**Returned Value**：Return error code  

```cpp
const std::string& getErrorMsg() const
```
**Instruction**：Get error message.

**Returned Value**：Return error message.

###.6 Banner

Banner Ads

Main interface and parameters (for other interface please refer to 5.2.3).

```cpp
void setShowRect(int x, int y, int w, int h)
```
**Instruction**：Set the display area for banner. Developers need to convert coordinates.   
**Parameter**：   
`x`： X coordinate on the upper left corner of the display area for banner ads, measured in pixels.   
    
`y`： Y coordinate on the upper left corner of the display area for banner ads, measured in pixels. 
  
`w`： Width of the display area for the banner ad, measured in pixels   

`h`： Height of the display area for the banner ad, measured in pixels   

```cpp
void show()
```
**Instruction**：Display ads, use after ads are successfully loaded.   

###.7 InterstitialAd
Interstitial Ad

Main interface and parameters (for other interface please refer to 5.2.3), 
```cpp
void show()
```
**Instruction**：Display ads, use after ads are successfully loaded.    

###.8 NativeAd

Native ads.

Native ads data will be returned to users after successfully acquired, including 4 parts, title, detailed description, icon url and cover image url. Users can access relevant information via the following interface after ads are successfully loaded. 

Main interface and parameters (for other interface please refer to 5.2.3).

```cpp
const std::string& getTitle() const
```

**Instruction**：Get the title for native ad. 

**Returned Value**：Return title for native ad.  

```cpp
const std::string& getDescription() const
```

**Instruction**：Get detailed description for native ad.

**Returned Value**：Return detailed description for native ad.

```cpp
const std::string& getIconUrl() const
```
**Instruction**：Get icon url for native ad.

**Returned Value**：Return icon url for native ad.


```cpp
const std::string& getCoverUrl() const
```
**Instruction**：Get cover image url for native ad.

**Returned Value**：Return cover image url for native ad.

###.9 NativeAdRequestBuilder
Native ads request parameter Builder is used to assemble all Native ads parameters, except common parameters (pub, testDeviceId), created by AdRequestOption::newNativeBuilder.

Main interface and parameter description

```cpp
NativeAdRequestBuilder& requestExternalResource(bool switcher)
```
**Instruction**：Only use for Native ads when large pic resources are needed. If the little icon and text are enough, there is no need to request for large pic resources, and the `switcher` can be set as “false”, default as true. 
**Parameter**：   

`switcher`:Whether to request the large image resources.   

```cpp
NativeAdRequestBuilder& requestCoverImageSize(int width, int height)
```
**Instruction**：Only use for the request size of the cover picture.  
**Parameter**：   

`width`:Width, in Pixels  
`height`:Height, in Pixels
